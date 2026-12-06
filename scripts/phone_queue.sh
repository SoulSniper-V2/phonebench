#!/bin/zsh
# Serialized phone work (cloud decision models only): wait until the iPhone is connected, then run every pending job. The runner skips trials
# that already finished, so rerunning this is always safe. Clef stops at Cloudflare's daily free allocation;
# the loop retries after the 00:00 UTC reset. PHONEBENCH_DEVICE comes from ~/.config/phonebench/env.
cd "$(dirname "$0")/.."
source ~/.config/phonebench/env 2>/dev/null
# Pinned driver: every published phone trial used phonedriver 0.1.7 (0.2.0 changed the CLI).
export PHONEBENCH_DEVICE PHONEDRIVER_BIN
log=runs/batch-queue.log
connected() { "$PHONEDRIVER_BIN" devices 2>/dev/null | grep -qi "${PHONEBENCH_DEVICE#ios:}"; }
run() { echo "== $(date -u +%FT%TZ) $*" >> $log; python3 -u -m phonebench.runner --device-kind phone --out runs "$@" >> $log 2>&1; }
while [ ! -e STOP ]; do
  until connected; do sleep 60; done
  for m in clef-omni clef-flash clef; do connected && run --providers $m --repeats 1; done
  connected && run --providers jev-1.14 jev-1.13 gemini-decision-1 --first-repeat 1 --repeats 2
  # Screenshot ablation: same tasks with the accessibility tree only (cloud models; the local 3060 is retired).
  connected && run --providers jev-1.14 gemini-decision-1 --obs-mode tree --repeats 1
  echo "== $(date -u +%FT%TZ) pass complete" >> $log
  # A locked phone stops every job: retry each minute until it is unlocked; otherwise wait 30 min.
  if tail -3 $log | grep -q "device is locked"; then sleep 60; else sleep 1800; fi
done
