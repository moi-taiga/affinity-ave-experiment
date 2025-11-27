#!/bin/sh
#SBATCH --nodes=1
#SBATCH --partition=swarm_h100
#SBATCH --mem=1850000MB
#SBATCH --time=10:00:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/data_processing/downsample/downsample_%j.out

# set directory
cd /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/

# activate conda environment
source activate affinity

# downsample h5ad file
python /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/scripts/data_processing/downsample_h5ad.py \
    /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/tabulaSapiens.h5ad \
    --n_cells=100000 \
    --celltype_key="cell_type"