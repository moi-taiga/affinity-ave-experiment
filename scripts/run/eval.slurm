#!/bin/bash
#SBATCH --job-name=eval-avae
#SBATCH --partition=scavenger
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=6
#SBATCH --time=00:40:00
#SBATCH --output=/mainfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/eval/%j.out

# Set working directory
cd /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/results/results_7896894_16_56_22_10_2025
echo "Working directory set to: $(pwd)"

# Load conda environment
source /iridisfs/ixsoftware/conda/miniconda-py3/etc/profile.d/conda.sh
source activate affinity

# Print active environment
echo "Conda environment '$CONDA_DEFAULT_ENV' is active."

# Set the maximum number of threads for NumExpr
export NUMEXPR_MAX_THREADS=${SLURM_CPUS_PER_TASK}

# Run the script
python /mainfs/ddnb/affinity/affinity-vae-omics/run.py \
    --config_file /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/eval_config.yml \
    --datapath /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/input_arrays_IABT \
    --classes /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/class_lst_IABT.csv \
    --eval \
    --state /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/results/results_7896894_16_56_22_10_2025/states/avae_16_56_22_10_2025_E119_16_0.pt \
    --meta /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/results/results_7896894_16_56_22_10_2025/states/meta_16_56_22_10_2025_E119_16_0.pkl \