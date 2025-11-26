#!/bin/bash
#SBATCH --job-name=avae
#SBATCH --partition=scavenger_l4
#SBATCH --nodes=1
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:10:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/run/%j.out

# Load conda environment
source /iridisfs/ixsoftware/conda/miniconda-py3/etc/profile.d/conda.sh
source activate affinity

# Print active environment
echo "Conda environment '$CONDA_DEFAULT_ENV' is active."


# Set working directory
# change the working directory to the correct experiment results directory
cd /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/results/
# print the working directory
echo working directory set to: `pwd`


# Set the maximum number of threads for NumExpr
export NUMEXPR_MAX_THREADS=${SLURM_CPUS_PER_TASK}


# Run the script
python /iridisfs/ddnb/affinity/affinity-vae-omics/run.py \
    --config_file /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/config.yml \
    --datapath /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/input_arrays \
    --classes /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/class_lst.csv \
    --new_out \
    --beta 0.001 \
    --depth 4 \
    --channels 256 \
    --latent_dims 32 \
    --limit 2000 \
    --batch 32 \
    --epochs 40 \
    --freq_all 20 \
    --learning 0.00025 \

