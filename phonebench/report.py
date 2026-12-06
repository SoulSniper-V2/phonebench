"""Aggregate a release's trials.jsonl into summary.json (for the site) and RESULTS.md.

    python -m phonebench.report results/v0.7
"""
import collections
import json
import math
from pathlib import Path
import statistics
import sys

ORDER = ['jev-1.14', 'jev-1.13', 'gemini-decision-1', 'clef-flash', 'clef', 'clef-omni', 'strands-2b']
LABEL = {'jev-1.14': 'Jev 1.14', 'jev-1.13': 'Jev 1.13', 'gemini-decision-1': 'Gemini Decision 1',
         'clef-flash': 'Clef Flash', 'clef': 'Clef', 'clef-omni': 'Clef Omni', 'strands-2b': 'Strands Decider 2B (local)'}
MODES = ['pass', 'false_finish', 'wrong_answer', 'reached_no_finish', 'stuck_loop', 'timeout', 'false_infeasible',
         'missed_infeasible', 'wandered_infeasible', 'invalid_choice']


def wilson(k, n, z=1.96):
    if not n:
        return (0.0, 0.0)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def q(xs, f):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    i = (len(xs) - 1) * f
    lo, hi = math.floor(i), math.ceil(i)
    return round(xs[lo] + (xs[hi] - xs[lo]) * (i - lo), 3)


def load(release):
    rows = [json.loads(l) for l in open(Path(release) / 'trials.jsonl')]
    scored = [r for r in rows if r['status'] == 'finished' and 'excluded_reason' not in r and r.get('obs_mode', 'tree+image') == 'tree+image' and r.get('device_kind', 'phone') == 'phone' and r.get('track') != 'judged']
    return rows, scored


def summarize(release):
    rows, scored = load(release)
    by = collections.defaultdict(list)
    for r in scored:
        by[r['provider']].append(r)
    providers = [p for p in ORDER if p in by] + sorted(p for p in by if p not in ORDER)
    tasks = sorted({r['task'] for r in scored})
    # Headline = mean over tasks of per-task pass rate, so tasks with more repeats don't dominate.
    models = []
    for p in providers:
        rs = by[p]
        per_task = collections.defaultdict(list)
        for r in rs:
            per_task[r['task']].append(r['success'])
        task_rate = statistics.mean(sum(v) / len(v) for v in per_task.values())
        k, n = sum(r['success'] for r in rs), len(rs)
        passes = [r for r in rs if r['success']]
        calls = [ms for r in rs for ms in r.get('model_ms_per_call', [])]
        feas = [r for r in rs if not r['infeasible']]
        modes = collections.Counter(r['failure_mode'] for r in rs)
        tot = math.fsum(r['task_s'] for r in rs) or 1  # fsum: exact, identical on every Python version
        models.append({
            'id': p, 'label': LABEL.get(p, p), 'trials': n, 'passes': k, 'pass_rate': k / n, 'ci95': wilson(k, n),
            'task_macro_pass_rate': task_rate, 'tasks_covered': len(per_task),
            # Ranked only once a model has covered most of the suite; a partial pass is listed, not ranked.
            'ranked': len(per_task) >= 0.8 * len(tasks),
            'median_task_s_pass': q([r['task_s'] for r in passes], .5), 'median_task_s': q([r['task_s'] for r in rs], .5),
            'median_actions_pass': q([r['n_actions'] for r in passes], .5),
            'decision_ms_p50': q(calls, .5), 'decision_ms_p90': q(calls, .9), 'decision_ms_p99': q(calls, .99),
            'median_input_tokens': q([r['input_tokens'] for r in rs], .5), 'median_output_tokens': q([r['output_tokens'] for r in rs], .5),
            'time_split': {'model': round(math.fsum(r['model_s'] for r in rs) / tot, 6), 'device': round(math.fsum(r['action_s'] + r['observe_s'] for r in rs) / tot, 6)},
            'false_finish_rate': modes['false_finish'] / max(1, len(feas)),
            'failure_modes': {m: modes[m] for m in MODES if modes[m]},
            'by_category': {c: [sum(r['success'] for r in rs if r['category'] == c), sum(1 for r in rs if r['category'] == c)] for c in sorted({r['category'] for r in rs})},
            'by_difficulty': {c: [sum(r['success'] for r in rs if r['difficulty'] == c), sum(1 for r in rs if r['difficulty'] == c)] for c in ('easy', 'medium', 'hard')},
        })
    models.sort(key=lambda m: -m['task_macro_pass_rate'])
    matrix = {t: {p: [[r['success'], r['task_s'], r['n_actions'], r['failure_mode']] for r in by[p] if r['task'] == t] for p in providers} for t in tasks}
    meta = {t: next({'category': r['category'], 'difficulty': r['difficulty'], 'infeasible': r['infeasible']} for r in scored if r['task'] == t) for t in tasks}
    ablation, abl_dev = {}, {}
    for r in rows:
        if r['status'] == 'finished' and 'excluded_reason' not in r:
            key = (r['provider'], r.get('obs_mode', 'tree+image'))
            ablation.setdefault(key, []).append(r['success'])
            abl_dev.setdefault((r['provider'], r.get('obs_mode', 'tree+image'), r.get('device_kind', 'phone')), []).append(r['success'])
    on_phone = [r for r in rows if r.get('device_kind', 'phone') == 'phone' and r.get('obs_mode', 'tree+image') == 'tree+image' and r.get('track') != 'judged']
    excluded = collections.Counter((r.get('excluded_reason') or r['status']).split('\n')[0][:60] for r in on_phone if r['status'] != 'finished' or 'excluded_reason' in r)
    sim = collections.defaultdict(list)
    for r in rows:
        if r.get('device_kind') == 'sim' and r.get('obs_mode', 'tree+image') == 'tree+image' and r['status'] == 'finished' and 'excluded_reason' not in r:
            sim[r['provider']].append(r)
    sim_models = sorted(({'id': p, 'label': LABEL.get(p, p), 'passes': sum(r['success'] for r in v), 'trials': len(v),
                          'ci95': wilson(sum(r['success'] for r in v), len(v)), 'tasks': len({r['task'] for r in v}),
                          'median_task_s_pass': q([r['task_s'] for r in v if r['success']], .5),
                          'decision_ms_p50': q([ms for r in v for ms in r.get('model_ms_per_call', [])], .5),
                          'failure_modes': dict(collections.Counter(r['failure_mode'] for r in v))} for p, v in sim.items()),
                        key=lambda m: -m['passes'] / m['trials'])
    return {'release': Path(release).name, 'n_trials': len(rows), 'n_scored': len(scored), 'n_tasks': len(tasks), 'models': models,
            'matrix': matrix, 'task_meta': meta, 'excluded': dict(excluded), 'sim_models': sim_models,
            'n_phone_attempts': len(on_phone),
            'judged': {p: [sum(r['success'] for r in v), len(v)] for p in providers + sorted({r['provider'] for r in rows} - set(providers))
                       for v in [[r for r in rows if r['provider'] == p and r.get('track') == 'judged' and r['status'] == 'finished' and 'excluded_reason' not in r]] if v},
            'provenance': {'devices': dict(collections.Counter(f"{(r.get('device') or {}).get('model')} · {(r.get('device') or {}).get('os')}" for r in rows if r.get('device'))),
                           'versions': dict(collections.Counter(f"suite {v.get('suite')} · harness {v.get('harness')} · phonedriver {v.get('phonedriver')}" for r in rows for v in [r.get('versions')] if v)),
                           'unstamped_trials': sum(1 for r in rows if not r.get('versions'))},
            'ablation': {f'{p}|{m}': [sum(v), len(v)] for (p, m), v in sorted(ablation.items())},
            'ablation_by_device': {f'{p}|{m}|{dv}': [sum(v), len(v)] for (p, m, dv), v in sorted(abl_dev.items())},
            'dates': sorted({r['trial'][:8] for r in rows})}


def markdown(S):
    pct = lambda x: f'{x * 100:.0f}%'
    o = [f"# PhoneBench results — {S['release']}", '',
         f"{S['n_scored']} scored trials on a physical iPhone, {S['n_tasks']} tasks, {len(S['models'])} decision models. "
         f"{sum(S['excluded'].values())} phone attempts were excluded for harness reasons (listed at the end) and never counted as model failures. "
         "Simulator trials and screenshot-free trials are reported in their own sections, never pooled with the phone score.", '',
         '| Rank | Model | Score (task-macro) | Pass / trials | 95% CI | Median time to pass | Median actions to pass | Decision p50 / p90 | Input tokens / task | Model share of time | False finish rate |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    for i, m in enumerate(S['models'], 1):
        o.append(f"| {i} | {m['label']} | **{pct(m['task_macro_pass_rate'])}** | {m['passes']}/{m['trials']} | {pct(m['ci95'][0])}–{pct(m['ci95'][1])} | "
                 f"{m['median_task_s_pass']} s | {m['median_actions_pass']} | {m['decision_ms_p50']:.0f} / {m['decision_ms_p90']:.0f} ms | {m['median_input_tokens']:,.0f} | "
                 f"{pct(m['time_split']['model'])} | {pct(m['false_finish_rate'])} |")
    o += ['', '## By difficulty', '', '| Model | ' + ' | '.join(['easy', 'medium', 'hard']) + ' |', '|---|---|---|---|']
    for m in S['models']:
        o.append(f"| {m['label']} | " + ' | '.join(f"{a}/{b}" if b else '–' for a, b in (m['by_difficulty'][d] for d in ('easy', 'medium', 'hard'))) + ' |')
    cats = sorted({c for m in S['models'] for c in m['by_category']})
    o += ['', '## By category', '', '| Model | ' + ' | '.join(cats) + ' |', '|---|' + '---|' * len(cats)]
    for m in S['models']:
        o.append(f"| {m['label']} | " + ' | '.join(f"{m['by_category'][c][0]}/{m['by_category'][c][1]}" if c in m['by_category'] else '–' for c in cats) + ' |')
    o += ['', '## Failure modes', '', '| Model | ' + ' | '.join(MODES[1:]) + ' |', '|---|' + '---|' * (len(MODES) - 1)]
    for m in S['models']:
        o.append(f"| {m['label']} | " + ' | '.join(str(m['failure_modes'].get(x, 0)) for x in MODES[1:]) + ' |')
    o += ['', '## Every task', '', '✅ pass · ❌ fail, with seconds and actions per trial.', '',
          '| Task | Category | Difficulty | ' + ' | '.join(m['label'] for m in S['models']) + ' |', '|---|---|---|' + '---|' * len(S['models'])]
    for t, cells in S['matrix'].items():
        meta = S['task_meta'][t]
        row = []
        for m in S['models']:
            trials = cells.get(m['id'], [])
            row.append(' '.join(('✅' if ok else '❌') + f'{s:.0f}s/{a}' for ok, s, a, _ in trials) or '–')
        o.append(f"| `{t}` | {meta['category']} | {meta['difficulty']} | " + ' | '.join(row) + ' |')
    if S.get('judged'):
        o += ['', '## Judged track', '', 'Open-ended goals (best coffee nearby, a useful Reddit post, a short tutorial). Claude Opus 5.5 grades each '
              'trajectory against the task rubric; verdicts and reasons are in `judgments.json`. Not part of the headline score.', '',
              '| Model | Pass / trials |', '|---|---|'] + [f"| {LABEL.get(p, p)} | {a}/{b} |" for p, (a, b) in S['judged'].items()]
    if S.get('sim_models'):
        o += ['', '## Simulator track', '', 'iOS Simulator, the tasks that run there (built-in apps and Safari). Reported separately from the phone.', '',
              '| Model | Pass / trials | 95% CI | Tasks | Median time to pass | Decision p50 |', '|---|---|---|---|---|---|']
        for m in S['sim_models']:
            o.append(f"| {m['label']} | {m['passes']}/{m['trials']} | {pct(m['ci95'][0])}–{pct(m['ci95'][1])} | {m['tasks']} | "
                     f"{m['median_task_s_pass'] if m['median_task_s_pass'] is not None else '–'} s | {m['decision_ms_p50']:.0f} ms |")
    abl = S.get('ablation_by_device') or {}
    pairs = sorted({(k.split('|')[0], k.split('|')[2]) for k in abl if k.split('|')[1] == 'tree'})
    if pairs:
        o += ['', '## Observation ablation', '', 'Same model, same device, with and without the screenshot (all trials, not only the scored phone set).', '',
              '| Model | Device | Tree + screenshot | Tree only |', '|---|---|---|---|']
        for p, dv in pairs:
            cell = lambda m: '{}/{} ({:.0f}%)'.format(*abl[f'{p}|{m}|{dv}'], 100 * abl[f'{p}|{m}|{dv}'][0] / abl[f'{p}|{m}|{dv}'][1]) if f'{p}|{m}|{dv}' in abl else '–'
            o.append(f"| {LABEL.get(p, p)} | {dv} | {cell('tree+image')} | {cell('tree')} |")
    P = S.get('provenance') or {}
    if P:
        o += ['', '## Provenance', '', 'Trials from 2026-11-25 on record the device, the OS and hashes of the task suite and the harness '
              '(`phonebench/version.py`). Results are comparable only within one suite hash.', '']
        o += [f'- {n} × {k}' for k, n in sorted(P.get('devices', {}).items(), key=lambda kv: -kv[1])]
        o += [f'- {n} × {k}' for k, n in sorted(P.get('versions', {}).items(), key=lambda kv: -kv[1])]
        o += [f"- {P.get('unstamped_trials', 0)} earlier trials predate stamping"]
    o += ['', '## Excluded trials', ''] + [f'- {v} × {k}' for k, v in sorted(S['excluded'].items(), key=lambda kv: -kv[1])]
    return '\n'.join(o) + '\n'


def main():
    release = Path(sys.argv[1] if len(sys.argv) > 1 else 'results/latest')
    S = summarize(release)
    (release / 'summary.json').write_text(json.dumps(S, indent=1, default=list) + '\n')
    (release / 'RESULTS.md').write_text(markdown(S))
    print(markdown(S)[:3000])


if __name__ == '__main__':
    main()
