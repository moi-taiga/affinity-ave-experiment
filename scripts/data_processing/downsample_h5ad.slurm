#!/bin/sh
#SBATCH --nodes=1
#SBATCH --partition=amd
#SBATCH --cpus-per-task=8
#SBATCH --mem=100G
#SBATCH --time=01:00:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/data_processing/downsample/downsample_%j.out

# set directory
cd /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/age/

# activate conda environment
# need to use source on IRIDISX
source /iridisfs/ixsoftware/conda/miniconda-py3/etc/profile.d/conda.sh
source activate affinity

# downsample h5ad file
python /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/scripts/data_processing/downsample_h5ad.py /iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/age/immuneAge.h5ad --n_cells=300000