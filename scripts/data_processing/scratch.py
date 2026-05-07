### LOAD THE DATA

import scanpy as sc 
adata = sc.read_h5ad('/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/ScaleBioPBMC_qc.h5ad')


# count the number of cells per celltype_level_1
celltype_counts = adata.obs['celltype_level_1'].value_counts()

# Filter out "other" celltype
adata = adata[adata.obs["celltype_level_1"] != "other"].copy()

# Save the adata to a h5ad file
adata.write_h5ad('/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/ScaleBioPBMC_qc.h5ad')