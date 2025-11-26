#!/bin/bash

# change the working directory to the correct experiment results directory
cd /home/mtn1n22/affinity/experiments/affinity-ave-experiment/results/
# print the working directory
echo working directory set to: `pwd`


# Define arrays for the parameters
limits=(4000)                         # values for --limit
betas=(0.005)                       # values for --beta
depths=(4)                          # values for --depth
channels=(256 512)                   # values for --channels
latent_dims=(16 32 64)                 # values for --latent_dims
lrs=(0.00025)                          # values for --learning
batch=(64)                                # values for --batch
epochs=(120)                              # values for --epochs
pose_dims=(0)                             # values for --pose_dims

# Print the number of jobs to be submitted
echo "Number of jobs to be submitted: $((${#betas[@]} * ${#depths[@]} * ${#channels[@]} * ${#latent_dims[@]} * ${#limits[@]} * ${#batch[@]} * ${#epochs[@]} * ${#lrs[@]} * ${#pose_dims[@]}))"


# Iterate through the combinations of parameters
for beta in "${betas[@]}"; do
    for depth in "${depths[@]}"; do
        for channel in "${channels[@]}"; do
            for latent_dim in "${latent_dims[@]}"; do
                for limit in "${limits[@]}"; do
                    for b in "${batch[@]}"; do
                        for epoch in "${epochs[@]}"; do
                            for lr in "${lrs[@]}"; do
                                for pose_dim in "${pose_dims[@]}"; do
                                    # Construct a unique job name for each combination
                                    job_name="avae_b_${beta}_dep_${depth}_chan_${channel}_lat_${latent_dim}_lim_${limit}_batch_${b}_ep_${epoch}_lr_${lr}_pose_${pose_dim}"
                                    
                                    # Submit the job with the current combination of parameters
                                    sbatch <<- EOF
#!/bin/bash
#SBATCH --job-name=${job_name}
#SBATCH --partition=batch
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --time=01:00:00
#SBATCH --mail-type=NONE
#SBATCH --mail-user=mtn1n22@soton.ac.uk
#SBATCH --output=/home/mtn1n22/affinity/experiments/affinity-ave-experiment/slurm_outputs/run/%j.out

module load conda
source /iridisfs/ixsoftware/conda/miniconda-py3/etc/profile.d/conda.sh
source activate affinity

# print the conda active environment
echo "conda environment \" "$CONDA_DEFAULT_ENV" \" is active."

# print starting message
echo "Starting affinity-vae-omics script with parameters: beta=${beta}, depth=${depth}, channels=${channel}, latent_dims=${latent_dim}, limit=${limit}, batch=${b}, epochs=${epoch}, lr=${lr}, pose_dims=${pose_dim}...."

# run the affinity-vae-omics script.
python /home/mtn1n22/affinity/affinity-vae-omics/run.py \
    --config_file /mainfs/ddnb/affinity/experiments/affinity-ave-experiment/config.yml \
    --datapath /home/mtn1n22/affinity/experiments/affinity-ave-experiment/input_arrays_PBMC \
    --classes /home/mtn1n22/affinity/experiments/affinity-ave-experiment/class_lst_PBMC.csv \
    --new_out \
    --beta ${beta} \
    --depth ${depth} \
    --channels ${channel} \
    --latent_dims ${latent_dim} \
    --limit ${limit} \
    --batch ${b} \
    --epochs ${epoch} \
    --learning ${lr} \
    --pose_dims ${pose_dim}
EOF
                                done
                            done
                        done
                    done
                done
            done
        done
    done
done