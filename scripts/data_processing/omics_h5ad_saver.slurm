#!/bin/sh
#SBATCH --job-name=omics_h5ad_saver
#SBATCH --nodes=1
#SBATCH --partition=scavenger_l4
#SBATCH --cpus-per-task=1
#SBATCH --mem=20G
#SBATCH --time=00:40:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/data_processing/omic_saver/omics_h5ad_saver_%j.out


# Load conda environment
# using this for some reason.
eval "$(conda shell.bash hook)"
conda activate affinity

# Print active environment
echo "Conda environment '$CONDA_DEFAULT_ENV' is active."

python -u /iridisfs/ddnb/affinity/affinity-vae-omics/omics/omics_h5ad_saver.py \
    --h5ad_file "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/tabulaSapiens_qc_balanced.h5ad" \
    --input_arrays_path "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/input_arrays" \
    --class_lst_path "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/class_lst.csv" \
    --cell_type_column_name "cell_type" 
#    --ngenes 0