import scanpy as sc
import warnings
import os

warnings.filterwarnings("ignore")


class SingleCellProcessor:
    def __init__(self, h5ad_path, output_path, is_raw=True, silent_plots=True, subset_hvgs=False):
        """
        Initialize the processor.

        Parameters:
        - h5ad_path (str): Path to the input h5ad file. Must be a valid string ending with '.h5ad'.
        - output_path (str): Path to save the processed h5ad file. Must be a valid string ending with '.h5ad'.
        - is_raw (bool): Whether the input is raw counts (True) or already normalized (False).
        - silent_plots (bool): If True, plots are saved but not shown.
        - subset_hvgs (bool): If True, subset to highly variable genes after normalization.

        Raises:
        - ValueError: If `h5ad_path` or `output_path` is not a string or does not end with '.h5ad'.
        """
        if not isinstance(h5ad_path, str) or not h5ad_path.endswith('.h5ad'):
            raise ValueError("h5ad_path must be a string ending with '.h5ad'")
        if not isinstance(output_path, str) or not output_path.endswith('.h5ad'):
            raise ValueError("output_path must be a string ending with '.h5ad'")

        self.h5ad_path = h5ad_path
        self.output_path = output_path
        self.is_raw = is_raw
        self.silent_plots = silent_plots
        self.subset_hvgs = subset_hvgs
        self.adata = None

    def load_data(self):
        print("Loading the h5ad file...", flush=True)
        self.adata = sc.read_h5ad(self.h5ad_path)

    def run_full_pipeline(self):
        # Step 1: Filter low quality cells and genes
        sc.pp.filter_cells(self.adata, min_genes=200)
        sc.pp.filter_genes(self.adata, min_cells=3)

        # Step 2: Annotate mitochondrial genes
        print("Annotating mitochondrial genes...", flush=True)
        self.adata.var["mt"] = self.adata.var.feature_name.str.startswith("MT-")
        sc.pp.calculate_qc_metrics(self.adata, qc_vars=["mt"], percent_top=None, log1p=False, inplace=True)

        # Step 3: Generate QC plots
        print("Generating plots for QC...", flush=True)
        violin_save = "_violin_plot.png" if not self.silent_plots else None
        scatter_mt_save = "_total_counts_vs_pct_counts_mt.png" if not self.silent_plots else None
        scatter_genes_save = "_total_counts_vs_n_genes_by_counts.png" if not self.silent_plots else None

        sc.pl.violin(
            self.adata,
            ["n_genes_by_counts", "total_counts", "pct_counts_mt"],
            jitter=0.4,
            multi_panel=True,
            save=violin_save,
            show=not self.silent_plots
        )
        sc.pl.scatter(
            self.adata,
            x="total_counts",
            y="pct_counts_mt",
            save=scatter_mt_save,
            show=not self.silent_plots
        )
        sc.pl.scatter(
            self.adata,
            x="total_counts",
            y="n_genes_by_counts",
            save=scatter_genes_save,
            show=not self.silent_plots
        )

        # Step 4: QC Filtering
        print("QC filtering...")
        print("Checking number of cells before filtering:", self.adata.shape, flush=True)
        self.adata = self.adata[self.adata.obs.n_genes_by_counts < 5000, :]
        self.adata = self.adata[self.adata.obs.total_counts < 20000, :]
        self.adata = self.adata[self.adata.obs.pct_counts_mt < 15, :]
        print("Number of cells remaining after filtering:", self.adata.shape, flush=True)

        # Step 5: Normalization
        print("Normalizing the data...", flush=True)
        self.adata.layers["raw_counts"] = self.adata.X.copy()
        sc.pp.normalize_total(self.adata, target_sum=1e4)
        sc.pp.log1p(self.adata)

    def run_post_normalization(self):
        # Step 6: Highly variable genes
        print("Finding highly variable genes...", flush=True)
        sc.pp.highly_variable_genes(self.adata, n_top_genes=3000)
        # setting a fixed n of HVGs to ensure consistency across runs and evals

        # Step 7: Subset to HVGs
        self.adata = self.adata[:, self.adata.var.highly_variable]
        sc.pp.regress_out(self.adata, ['total_counts'])

    def save(self):
        os.makedirs(os.path.dirname(self.output_path), exist_ok=True)  # Ensure output directory exists
        modified_output_path = os.path.join(os.path.dirname(self.output_path), os.path.basename(self.output_path))
        print("Saving the processed AnnData object to file...", flush=True)
        self.adata.write(modified_output_path)
        print("Saved to:", modified_output_path, flush=True)

    def process(self):
        self.load_data()
        if self.is_raw:
            self.run_full_pipeline()
        else:
            print("Assuming data is normalized. Skipping QC and normalization.", flush=True)
        if self.subset_hvgs:
            self.run_post_normalization()
        self.save()



# Example usage
if __name__ == "__main__":

    h5ad_path = "/iridisfs/ddnb/affinity/experim...e/immuneAge_300000.h5ad"
    output_path = h5ad_path.replace('.h5ad', '_qc.h5ad')
    processor = SingleCellProcessor(h5ad_path,
                                    output_path,
                                    is_raw=True,
                                    silent_plots=True,
                                    subset_hvgs=False)
    processor.process()