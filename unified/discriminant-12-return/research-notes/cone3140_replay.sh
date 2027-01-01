#!/usr/bin/env bash
set -euo pipefail
# Assumes R841's v15.2995 frontier and legacy dependencies already restored.
# First restore all compact forests, then rebuild sequential exact partitions.
python cone3140_restore.py
python cone3124_select.py
python cone3127_partition.py cone3119_resume_frontier.txt cone3119_partition.json 14 cone3126_selected cone3126_records.txt cone3127 --rebuild
python cone3128_select.py
python cone3127_partition.py cone3127_resume_frontier.txt cone3127_partition.json 15 cone3128_selected cone3128_records.txt cone3129 --rebuild
python cone3132_select.py
python cone3127_partition.py cone3129_resume_frontier.txt cone3129_partition.json 11,12 cone3132_selected cone3132_records.txt cone3134 --rebuild
python cone3135_select.py
python cone3127_partition.py cone3134_resume_frontier.txt cone3134_partition.json "$(cat cone3135_depths.txt)" cone3135_selected cone3135_records.txt cone3136 --rebuild
python cone3138_select.py
python cone3127_partition.py cone3136_resume_frontier.txt cone3136_partition.json 16,17 cone3138_selected cone3138_records.txt cone3139 --rebuild
