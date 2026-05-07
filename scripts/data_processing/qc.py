import scanpy as sc
import os
import matplotlib.pyplot as plt

# --------- CONFIGURATION ---------
# Set paths to input and output files
h5ad_path = "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/ScaleBioPBMC.h5ad"
output_path = h5ad_path.replace('.h5ad', '_qc.h5ad')
# Ensure figure output directory exists
fig_dir = "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/data_processing_figures"
os.makedirs(fig_dir, exist_ok=True)

# Set parameters for QC and normalization
subset_hvgs = True     # If True, subset to highly variable genes after normalization

# --------- LOAD DATA ---------
print("Loading the h5ad file...")
adata = sc.read_h5ad(h5ad_path)


# --------- FILTER LOW QUALITY CELLS AND GENES ---------
# Ensure figure output directory exists
fig_dir = "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/data_processing_figures"
os.makedirs(fig_dir, exist_ok=True)

# Plot the distribution of the number of genes per cell
plt.figure(figsize=(8, 6))
plt.hist(adata.obs['n_genes_by_counts'], bins=500, color='skyblue', edgecolor='black')
plt.xlabel('Number of Genes per Cell')
plt.ylabel('Number of Cells')
plt.title('Distribution of Genes per Cell')
plt.axvline(x=250, color='red', linestyle='--', label='Suggested cutoff: 250 genes')
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_genes_per_cell.png")
plt.close()

# High-resolution plot near x=0 for genes per cell
max_x = 500
subset_genes = adata.obs['n_genes_by_counts'][adata.obs['n_genes_by_counts'] <= max_x]
plt.figure(figsize=(8, 6))
plt.hist(subset_genes, bins=200, color='skyblue', edgecolor='black')
plt.xlabel('Number of Genes per Cell')
plt.ylabel('Number of Cells')
plt.title(f'Distribution of Genes per Cell (x <= {max_x})')
plt.axvline(x=250, color='red', linestyle='--', label='Suggested cutoff: 250 genes')
plt.xlim(left=0, right=max_x)
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_genes_per_cell_zoom.png")
plt.close()

# Plot the distribution of the number of cells per gene
plt.figure(figsize=(8, 6))
plt.hist((adata.X > 0).sum(axis=0).A1, bins=500, color='lightgreen', edgecolor='black')
plt.xlabel('Number of Cells per Gene')
plt.ylabel('Number of Genes')
plt.title('Distribution of Cells per Gene')
plt.axvline(x=4, color='red', linestyle='--', label='Suggested cutoff: 4 cells')
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_cells_per_gene.png")
plt.close()

# High-resolution plot near x=0 for cells per gene
max_cells_x = 20
cells_per_gene = (adata.X > 0).sum(axis=0).A1
subset_cells = cells_per_gene[cells_per_gene <= max_cells_x]
plt.figure(figsize=(8, 6))
plt.hist(subset_cells, bins=40, color='lightgreen', edgecolor='black')
plt.xlabel('Number of Cells per Gene')
plt.ylabel('Number of Genes')
plt.title(f'Distribution of Cells per Gene (x <= {max_cells_x})')
plt.axvline(x=4, color='red', linestyle='--', label='Suggested cutoff: 4 cells')
plt.xlim(left=0, right=max_cells_x)
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_cells_per_gene_zoom.png")
plt.close()

# Remove cells with fewer than 250 genes detected
sc.pp.filter_cells(adata, min_genes=250)
# Remove genes detected in fewer than 4 cells
sc.pp.filter_genes(adata, min_cells=4)
# print basic info about the dataset
print("Initial AnnData shape:", adata.shape)
print("Observations (cells) columns:", adata.obs.columns)
print("Variables (genes) columns:", adata.var.columns)

# --------- ANNOTATE MITOCHONDRIAL GENES ---------
print("Annotating mitochondrial genes...")
if "mt" not in adata.var.columns and "MT" not in adata.var.columns:
    adata.var["mt"] = adata.var.feature_name.str.startswith("MT-")
else:
    print("Mitochondrial gene annotation already exists in adata.var.")

sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], percent_top=None, log1p=False, inplace=True)
# check if that worked, by printing the final 5 columns of adata.var
print(adata.var.head().iloc[:, -5:])

# --------- GENERATE QC PLOTS ---------
print("Generating plots for QC...")
#set the figdir for scanpy
sc.settings.figdir = "/iridisfs/ddnb/affinity/experiments/affinity-ave-experiment/data/data_processing_figures"

# Violin plot for QC metrics
sc.pl.violin(
    adata,
    ["n_genes_by_counts", "total_counts", "pct_counts_mt"],
    jitter=0.4,
    multi_panel=True,
    save="_violin_plot.png",
    show=False
)

# Scatter plot: total counts vs percent mitochondrial
sc.pl.scatter(
    adata,
    x="total_counts",
    y="pct_counts_mt",
    save="_total_counts_vs_pct_counts_mt.png",
    show=False
)
# Scatter plot: total counts vs number of genes
sc.pl.scatter(
    adata,
    x="total_counts",
    y="n_genes_by_counts",
    save="_total_counts_vs_n_genes_by_counts.png",
    show=False
)

# --------- QC FILTERING ---------
# --------- FILTER LOW QUALITY CELLS AND GENES ---------
print("QC filtering...")
print("Checking number of cells before filtering:", adata.shape)
# Filter cells with too many genes, counts, or high mitochondrial percentage
adata = adata[adata.obs.n_genes_by_counts < 6000, :]
adata = adata[adata.obs.total_counts < 20000, :]
# remove too few counts under 600
#adata = adata[adata.obs.total_counts > 600, :]
#
adata = adata[adata.obs.pct_counts_mt < 3, :]
print("Number of cells remaining after filtering:", adata.shape)

# Plot the distribution of the number of genes per cell
plt.figure(figsize=(8, 6))
plt.hist(adata.obs['n_genes_by_counts'], bins=500, color='skyblue', edgecolor='black')
plt.xlabel('Number of Genes per Cell')
plt.ylabel('Number of Cells')
plt.title('Distribution of Genes per Cell')
plt.axvline(x=600, color='red', linestyle='--', label='Suggested cutoff: 250 genes')
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_genes_per_cell.png")
plt.close()

# High-resolution plot near x=0 for genes per cell
max_x = 1000
subset_genes = adata.obs['n_genes_by_counts'][adata.obs['n_genes_by_counts'] <= max_x]
plt.figure(figsize=(8, 6))
plt.hist(subset_genes, bins=200, color='skyblue', edgecolor='black')
plt.xlabel('Number of Genes per Cell')
plt.ylabel('Number of Cells')
plt.title(f'Distribution of Genes per Cell (x <= {max_x})')
plt.axvline(x=600, color='red', linestyle='--', label='Suggested cutoff: 250 genes')
plt.xlim(left=0, right=max_x)
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_genes_per_cell_zoom.png")
plt.close()

# Plot the distribution of the number of cells per gene
plt.figure(figsize=(8, 6))
plt.hist((adata.X > 0).sum(axis=0).A1, bins=500, color='lightgreen', edgecolor='black')
plt.xlabel('Number of Cells per Gene')
plt.ylabel('Number of Genes')
plt.title('Distribution of Cells per Gene')
plt.axvline(x=4, color='red', linestyle='--', label='Suggested cutoff: 4 cells')
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_cells_per_gene.png")
plt.close()

# High-resolution plot near x=0 for cells per gene
max_cells_x = 100
cells_per_gene = (adata.X > 0).sum(axis=0).A1
subset_cells = cells_per_gene[cells_per_gene <= max_cells_x]
plt.figure(figsize=(8, 6))
plt.hist(subset_cells, bins=40, color='lightgreen', edgecolor='black')
plt.xlabel('Number of Cells per Gene')
plt.ylabel('Number of Genes')
plt.title(f'Distribution of Cells per Gene (x <= {max_cells_x})')
plt.axvline(x=4, color='red', linestyle='--', label='Suggested cutoff: 4 cells')
plt.xlim(left=0, right=max_cells_x)
plt.legend()
plt.tight_layout()
plt.savefig(f"{fig_dir}/qc_cells_per_gene_zoom.png")
plt.close()

# print how many cells with fewer than 600 genes will be removed
num_cells_before = adata.n_obs
# Remove cells with fewer than 600 genes detected
sc.pp.filter_cells(adata, min_genes=600)

# Remove genes detected in fewer than 4 cells
sc.pp.filter_genes(adata, min_cells=4)


num_cells_after = adata.n_obs
print(f"Number of cells removed: {num_cells_before - num_cells_after}")



# --------- NORMALIZATION ---------
print("Normalizing the data...")
# Save raw counts in a separate layer
adata.layers["raw_counts"] = adata.X.copy()
# Normalize total counts per cell
sc.pp.normalize_total(adata, target_sum=1e4)
# Log-transform the data
sc.pp.log1p(adata)

if subset_hvgs:
    # --------- HIGHLY VARIABLE GENES ---------
    print("Finding highly variable genes...")
    sc.pp.highly_variable_genes(adata)
    # print number of HVGs found
    print(f"Number of highly variable genes identified: {adata.var.highly_variable.sum()}")
    # Subset to highly variable genes
    adata = adata[:, adata.var.highly_variable]

# print number of cells per celltype_level_1
print(f"Number of cells after QC and normalization: {adata.n_obs}")

# print the summary of cell types
print("Cell type distribution after QC and normalization:")
print(adata.obs['celltype_level_1'].value_counts())

# remove celltype with fewer than 00 cells
celltype_counts = adata.obs['cell_type'].value_counts()
celltypes_to_keep = celltype_counts[celltype_counts >= 00].index
adata = adata[adata.obs['cell_type'].isin(celltypes_to_keep), :]

# plot the number of cells per celltype 
plt.figure(figsize=(10, 6))
adata.obs['celltype_level_1'].value_counts().plot(kind='bar', color='lightcoral', edgecolor='black')
plt.xlabel('Cell Type')
plt.ylabel('Number of Cells')
plt.title('Number of Cells per Cell Type after QC and Normalization')
plt.tight_layout()
plt.savefig(f"{fig_dir}/cell_type_distribution_post_qc.png")
plt.close()
# plt.savefig(f"{fig_dir}/celltype_level_1_distribution_post_qc.png")
# plt.close()

# --------- SAVE PROCESSED DATA ---------
os.makedirs(os.path.dirname(output_path), exist_ok=True)  # Ensure output directory exists
print("Saving the processed AnnData object to file...")
adata.write(output_path)
print("Saved to:", output_path)
