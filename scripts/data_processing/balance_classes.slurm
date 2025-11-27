#!/bin/sh
#SBATCH --nodes=1
#SBATCH --partition=swarm_h100
#SBATCH --mem=600GB
#SBATCH --time=01:00:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/data_processing/balance/balance_%j.out


# Load modules or activate your environment if needed
# module load python/3.10
source activate affinity

cd /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/scripts/data_processing

python /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/scripts/data_processing/balance_classes.py
