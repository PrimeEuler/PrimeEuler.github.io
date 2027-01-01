#!/usr/bin/env bash
set -euo pipefail
# Requires prior v15.3020 exact G3139 frontier and dependencies.
python cone3156_restore.py
python cone3143_select.py
python cone3127_partition.py cone3139_resume_frontier.txt cone3139_partition.json 18,19,20 cone3143_selected cone3143_records.txt cone3144 --rebuild
python cone3145_select.py
python cone3127_partition.py cone3144_resume_frontier.txt cone3144_partition.json "$(cat cone3145_depths.txt)" cone3145_selected cone3145_records.txt cone3147 --rebuild
python cone3148_select.py
python cone3127_partition.py cone3147_resume_frontier.txt cone3147_partition.json "$(cat cone3148_depths.txt)" cone3148_selected cone3148_records.txt cone3151 --rebuild
python cone3154_select.py
python cone3153_partition.py cone3151_resume_frontier.txt cone3151_partition.json "$(cat cone3154_depths.txt)" cone3154_selected cone3154_records.txt cone3155 --rebuild
python cone3149_collar.py cone3155_resume_frontier.txt cone3155_partition.json
