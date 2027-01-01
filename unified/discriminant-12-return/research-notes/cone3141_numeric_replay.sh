#!/usr/bin/env bash
set -euo pipefail
# Requires v15.2995/R841 legacy exact coefficient table and G3119 frontier.
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
for i in 3124 3125 3130 3133; do
    case $i in
        3124) name=cone3124_corner_cover ;;
        3125) name=cone3125_grouped_cover ;;
        3130) name=cone3130_selective_cover ;;
        3133) name=cone3133_product_probe ;;
    esac
    if [[ $i = 3133 ]]; then python cone3133_product_probe_build.py; else python cone${i}_build.py; fi
    g++ -std=c++17 -O3 -fopenmp -ffp-contract=off "$name.cpp" -o "$name"
done
python cone3124_select.py
for mode in 10 30; do ./cone3124_corner_cover "$mode" 96 50 cone3124_bench_roots.txt "cone3124_bench${mode}_records.txt" .5; done
for mode in 10 30 50; do ./cone3125_grouped_cover "$mode" 96 50 cone3124_bench_roots.txt "cone3125_grouped${mode}_records.txt" .5; done
for mode in 10 11 12 17 18; do ./cone3117_tracefree_cover "$mode" 48 50 cone3125_narrow_bench_roots.txt "cone3125_narrow${mode}_records.txt" .5; done
for mode in 10 50 70 90; do ./cone3130_selective_cover "$mode" 128 50 cone3128_shallow_roots.txt "cone3130_shallow${mode}_records.txt" .5; done
python cone3133_product_check.py
python cone3137_bench_account.py
python cone3131_deep_probe.py
./cone3117_tracefree_cover 10 128 50 cone3126_selected_roots.txt cone3126_records.txt .5
python cone3127_partition.py cone3119_resume_frontier.txt cone3119_partition.json 14 cone3126_selected cone3126_records.txt cone3127
python cone3128_select.py
./cone3117_tracefree_cover 10 96 50 cone3128_selected_roots.txt cone3128_records.txt .5
python cone3127_partition.py cone3127_resume_frontier.txt cone3127_partition.json 15 cone3128_selected cone3128_records.txt cone3129
python cone3132_select.py
./cone3130_selective_cover 70 512 50 cone3132_selected_roots.txt cone3132_records.txt .5
python cone3127_partition.py cone3129_resume_frontier.txt cone3129_partition.json 11,12 cone3132_selected cone3132_records.txt cone3134
python cone3135_select.py
./cone3117_tracefree_cover 10 64 60 cone3135_selected_roots.txt cone3135_records.txt .5
python cone3127_partition.py cone3134_resume_frontier.txt cone3134_partition.json "$(cat cone3135_depths.txt)" cone3135_selected cone3135_records.txt cone3136
python cone3138_select.py
./cone3117_tracefree_cover 10 80 60 cone3138_selected_roots.txt cone3138_records.txt .5
python cone3127_partition.py cone3136_resume_frontier.txt cone3136_partition.json 16,17 cone3138_selected cone3138_records.txt cone3139
