#!/usr/bin/env bash
set -euo pipefail
# Run from research-notes with the audited legacy dependencies and frontier
# payloads restored as in v15.2991. This replays the two exact forests.
python cone3107_restore.py
python cone3102_select.py > /dev/null
python cone3105_merge.py --rebuild > /dev/null
python cone3121_restore.py
python cone3111_select.py
python cone3113_partition.py --rebuild
python cone3118_select.py
python cone3119_partition.py --rebuild
