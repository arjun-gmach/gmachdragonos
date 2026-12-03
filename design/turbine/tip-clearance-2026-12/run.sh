#!/usr/bin/env bash
# Turbine tip-clearance and disc stress study.
#   ./run.sh                 316 rotor, default mesh
#   ./run.sh IN718 0.15      material, mesh size (mm)
# Needs: calculix-ccx, python3 with gmsh numpy matplotlib.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-$(nproc)}"
export CCX_NPROC_EQUATION_SOLVER="${CCX_NPROC_EQUATION_SOLVER:-$(nproc)}"
python3 run_study.py --material "${1:-316}" --mesh "${2:-0.3}"
