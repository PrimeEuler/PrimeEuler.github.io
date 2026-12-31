#!/usr/bin/env bash
set -euo pipefail
# Assumes legacy symbolic and source dependencies reconstructed as in R840,
# including cone3097_projected_orders.txt and cone3105_resume_frontier.txt.
export OMP_NUM_THREADS=4
python cone3109_amgm_tail.py
python cone3110_native_tail.py
cmp cone3110_native_orders.txt cone3097_projected_orders.txt
python cone3115_tensor_tail.py
python cone3116_tracefree_tail.py
python cone3111_build.py
python cone3114_rational_build.py
python cone3117_build.py
for name in cone3111_amgm_cover cone3114_rational_cover cone3117_tracefree_cover; do
    g++ -std=c++17 -O3 -fopenmp -ffp-contract=off "$name.cpp" -o "$name"
done
python cone3111_select.py
./cone3101_bestfirst 10 96 50 cone3111_bench_roots.txt cone3111_old10_records.txt .5
for mode in 10 11 15 16 17; do
    ./cone3111_amgm_cover "$mode" 96 50 cone3111_bench_roots.txt "cone3111_new${mode}_records.txt" .5
done
./cone3114_rational_cover 30 96 50 cone3111_bench_roots.txt cone3114_bench_records.txt .5
python cone3117_bench_select.py
for mode in 10 11 17; do
    ./cone3117_tracefree_cover "$mode" 64 50 cone3117_bench_roots.txt "cone3117_bench${mode}_records.txt" .5
done
python cone3120_bench_account.py
./cone3111_amgm_cover 10 256 50 cone3112_selected_roots.txt cone3112_records.txt .5
python cone3113_partition.py
python cone3118_select.py
./cone3117_tracefree_cover 10 160 50 cone3118_selected_roots.txt cone3118_records.txt .5
python cone3119_partition.py
