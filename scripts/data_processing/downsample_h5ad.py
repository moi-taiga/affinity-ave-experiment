import anndata
import numpy as np
import pandas as pd
import os  # Added to handle file path operations

def downsample_h5ad(input_file, n_cells=100000, celltype_key="cell_type"):
    """
    Downsample an .h5ad file to a specified number of cells, ensuring even representation of cell types.

    Parameters:
    -----------
    input_file : str
        Path to the input .h5ad file.
    n_cells : int
        Number of cells to downsample to. Default is 6000.
    celltype_key : str
        Key in `adata.obs` that contains cell type annotations.

    Returns:
    --------
    None
    """

    # Check if the input file exists
    if not os.path.isfile(input_file):
        raise FileNotFoundError(f"The file {input_file} does not exist.")


    # Load the .h5ad file
    print(f"Loading {input_file}...")
    adata = anndata.read_h5ad(input_file)
    print(f"Loaded {input_file} with {adata.n_obs} cells and {adata.n_vars} genes.")

    # Check if downsampling is needed
    if adata.n_obs <= n_cells:
        print(f"Dataset already has {adata.n_obs} cells, no downsampling needed.")
        return

    # Ensure the celltype_key exists in adata.obs
    if celltype_key not in adata.obs:
        raise ValueError(f"Key '{celltype_key}' not found in adata.obs. Please provide a valid cell type key.")

    # Perform stratified sampling
    celltype_counts = adata.obs[celltype_key].value_counts()
    print(f"Cell type distribution before downsampling:\n{celltype_counts}")

    # Calculate the number of cells to sample per cell type
    n_celltypes = len(celltype_counts)
    cells_per_type = max(1, n_cells // n_celltypes)

    sampled_indices = []
    for celltype, count in celltype_counts.items():
        celltype_indices = adata.obs[adata.obs[celltype_key] == celltype].index
        sample_size = min(cells_per_type, count)
        sampled_indices.extend(np.random.choice(celltype_indices, sample_size, replace=False))

    # Subset the AnnData object
    adata_downsampled = adata[sampled_indices, :].copy()

    # Generate dynamic output filename in the same directory as input_file
    base_name = os.path.splitext(os.path.basename(input_file))[0]
    output_dir = os.path.dirname(input_file)
    output_file = os.path.join(output_dir, f"{base_name}_{n_cells}.h5ad")

    # Save the downsampled dataset
    adata_downsampled.write_h5ad(output_file)
    print(f"Downsampled dataset to {len(sampled_indices)} cells and saved as {output_file}.")
    print(f"Cell type distribution after downsampling:\n{adata_downsampled.obs[celltype_key].value_counts()}")

if __name__ == "__main__":
    import argparse

    # Warning about avae limit option
    print("WARNING: Downsampling can be done with the 'limit' option in avae. Are you sure you want to continue?")

    # Set up argument parser
    parser = argparse.ArgumentParser(description="Downsample an .h5ad file to a specified number of cells.")
    parser.add_argument("input_file", type=str, help="Path to the input .h5ad file.")
    parser.add_argument("--n_cells", type=int, default=6000, help="Number of cells to downsample to (default: 6000).")
    parser.add_argument("--celltype_key", type=str, default="cell_type", help="Key in adata.obs for cell type annotations (default: 'cell_type').")

    # Parse arguments
    args = parser.parse_args()

    # Downsample the dataset with user-specified parameters
    downsample_h5ad(args.input_file, n_cells=args.n_cells, celltype_key=args.celltype_key)
