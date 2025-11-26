import scanpy as sc
import numpy as np

def filter_and_order_genes(template_adata, sample_adata):
    # Get template gene list
    template_genes = template_adata.var_names
    # Find intersection of genes
    common_genes = [gene for gene in template_genes if gene in sample_adata.var_names]
    # Subset and reorder sample to match template
    sample_filtered = sample_adata[:, common_genes].copy()
    # Ensure order matches template
    sample_filtered.var = sample_filtered.var.loc[template_genes.intersection(common_genes)]
    sample_filtered._inplace_subset_var(template_genes.intersection(common_genes))
    return sample_filtered

if __name__ == "__main__":
    # Paths to template and sample files
    template_path = "/mainfs/ddnb/affinity/experiments/affinity-ave-experiment/data/template.h5ad"
    sample_path = "/mainfs/ddnb/affinity/experiments/affinity-ave-experiment/data/sample.h5ad"

    # Load AnnData objects
    template_adata = sc.read_h5ad(template_path)
    sample_adata = sc.read_h5ad(sample_path)

    # Filter and reorder sample genes
    sample_filtered = filter_and_order_genes(template_adata, sample_adata)

    # Output path for filtered sample
    output_path = sample_path.replace('.h5ad', '_filtered_ordered.h5ad')
    sample_filtered.write_h5ad(output_path)
    print(f"Filtered and ordered sample AnnData saved to: {output_path}")
