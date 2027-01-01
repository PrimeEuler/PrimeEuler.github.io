#!/usr/bin/env bash
set -euo pipefail
# Requires v15.3020 numerical replay dependencies and compiled legacy executables.
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
python cone3146_gram_build.py
python cone3152_collar_build.py
for name in cone3146_gram_cover cone3152_collar_cover; do
  g++ -std=c++17 -O3 -fopenmp -ffp-contract=off "$name.cpp" -o "$name"
done
python cone3143_select.py
./cone3117_tracefree_cover 10 64 60 cone3143_selected_roots.txt cone3143_records.txt .5
python cone3127_partition.py cone3139_resume_frontier.txt cone3139_partition.json 18,19,20 cone3143_selected cone3143_records.txt cone3144
python cone3145_select.py
./cone3117_tracefree_cover 10 96 60 cone3145_selected_roots.txt cone3145_records.txt .5
python cone3127_partition.py cone3144_resume_frontier.txt cone3144_partition.json "$(cat cone3145_depths.txt)" cone3145_selected cone3145_records.txt cone3147
python cone3149_bench_select.py
for mode in 10 11 30 31 37 38; do
  ./cone3146_gram_cover "$mode" 48 60 cone3149_bench_roots.txt "cone3149_bench${mode}_records.txt" .5
done
python cone3150_point_control.py
python cone3148_select.py
./cone3130_selective_cover 70 4096 60 cone3148_selected_roots.txt cone3148_records.txt .5
python cone3127_partition.py cone3147_resume_frontier.txt cone3147_partition.json "$(cat cone3148_depths.txt)" cone3148_selected cone3148_records.txt cone3151
python cone3154_select.py
./cone3152_collar_cover 20 64 60 cone3154_selected_roots.txt cone3154_records.txt .5
python cone3153_partition.py cone3151_resume_frontier.txt cone3151_partition.json "$(cat cone3154_depths.txt)" cone3154_selected cone3154_records.txt cone3155
python cone3149_collar.py cone3155_resume_frontier.txt cone3155_partition.json
