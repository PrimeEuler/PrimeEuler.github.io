#!/bin/bash
# Wait for the phase-2 driver chain to finish, then retry the time-refined
# archive rows solo (no contention): (48,25) then (64,13).
cd ~/workspace/d12/lane_b/sandbox/runs/2026-12-15-gate2638-trace-discriminator || exit 1
export OPENBLAS_NUM_THREADS=1
while ! grep -q ALL_PHASES_DONE logs/stage3_driver2.log 2>/dev/null; do
  sleep 60
done
echo "driver2 done $(date -Is); starting (48,25) retry" >> logs/retry_chain.log
python3 work/stage2_archive.py 48 25 0.1 >> logs/retry_chain.log 2>&1
echo "(48,25) rc=$? $(date -Is)" >> logs/retry_chain.log
python3 work/stage2_archive.py 64 13 0.1 >> logs/retry_chain.log 2>&1
echo "(64,13) rc=$? $(date -Is)" >> logs/retry_chain.log
echo RETRY_CHAIN_DONE >> logs/retry_chain.log
