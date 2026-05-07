#!/bin/bash
#SBATCH --job-name=avae
#SBATCH --partition=amd
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --time=00:45:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/run/%j.out

# Set working directory
cd /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/results
echo "Working directory set to: $(pwd)"

# Load conda environment
source /iridisfs/ixsoftware/conda/miniconda-py3/etc/profile.d/conda.sh
source activate affinity

# Print active environment
echo "Conda environment '$CONDA_DEFAULT_ENV' is active."

# Set the maximum number of threads for NumExpr
export NUMEXPR_MAX_THREADS=${SLURM_CPUS_PER_TASK}

# Run the script
python /iridisfs/ddnb/affinity/affinity-vae-omics/run.py \
    --config_file /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/config.yml \
    --datapath /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/input_arrays \
    --classes /home/mtn1n22/affinity/experiments/affinity-ave-experiment/class_lst.csv \
    --new_out \
    --beta 0.001 \
    --depth 4 \
    --channels 256 \
    --latent_dims 48 \
    --limit 2000 \
    --batch 128 \
    --epochs 80 \
    --freq_all 20 \
    --learning 0.00025 \
    --affinity /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/affinity.csv \
    --gamma 0.01


