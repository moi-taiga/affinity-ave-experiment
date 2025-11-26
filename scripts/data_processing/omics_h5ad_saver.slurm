#!/bin/sh
#SBATCH --job-name=omics_h5ad_saver
#SBATCH --nodes=1
#SBATCH --partition=amd
#SBATCH --cpus-per-task=1
#SBATCH --mem=30G
#SBATCH --time=00:30:00
#SBATCH --output=/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/slurm_outputs/data_processing/omic_saver/omics_h5ad_saver_%j.out


# Load conda environment
# using this for some reason.
eval "$(conda shell.bash hook)"
conda activate affinity

# Print active environment
echo "Conda environment '$CONDA_DEFAULT_ENV' is active."

python -u /iridisfs/ddnb/affinity/affinity-vae-omics/omics/omics_h5ad_saver.py \
    --h5ad_file "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/age/immuneAge_300000_qc.h5ad" \
    --input_arrays_path "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/input_arrays_IABT" \
    --class_lst_path "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/class_lst_IABT.csv" \
    --cell_type_column_name "cell_type" 
#    --ngenes 0