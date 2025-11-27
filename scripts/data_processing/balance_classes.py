import scanpy as sc
import numpy as np
import pandas as pd

def balance_classes(adata, class_key):

    # print shape 
    print(adata.shape)

    # remove cells of class "other" from adata
    adata = adata[adata.obs[class_key] != 'other'].copy()

    with pd.option_context('display.max_rows', None):  # Temporarily allow unlimited rows
        print(adata.obs[class_key].value_counts())

    # reduce the number of cells in each class to the minimum count
    min_count = adata.obs[class_key].value_counts().min()
    balanced_indices = []

    for celltype, group in adata.obs.groupby(class_key):
        sampled = np.random.choice(group.index, min_count, replace=False)
        balanced_indices.extend(sampled)

    adata_balanced = adata[balanced_indices].copy()

    # print new class counts
    print("Balanced class counts:")
    print(adata_balanced.obs[class_key].value_counts())

    # print shape
    print("Balanced adata shape:", adata_balanced.shape)

    return adata_balanced

if __name__ == "__main__":

    #adata_path =
    #class_key = "celltype_level_1"
    adata_path = "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/tabulaSapiens_qc.h5ad"
    class_key = "cell_type"

    adata = sc.read_h5ad(adata_path)
    adata_balanced = balance_classes(adata, class_key)

    
    # Default output path based on input filename
    output_path = adata_path.replace('.h5ad', '_balanced.h5ad')
    adata_balanced.write_h5ad(output_path)
    print(f"Balanced AnnData saved to: {output_path}")