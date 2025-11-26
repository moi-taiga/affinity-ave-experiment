# Affinity-Ave Experiment

## Project Overview

This repository will be used to analyze Tabula Sapiens single-cell data using affintiyVAE to represent cells in a latent space.
The goal is to investigate whether incorporating a precomputed cell type affinity matrix can improve the quality or interpretability of the latent space.

## Plan Outline

1. **Data Acquisition and Preprocessing**
   - Obtain Tabula Sapiens data.
   - Preprocess data (normalization, filtering, etc.).

2. **VAE Model**
   - Train a VAE on the processed data to obtain latent representations.

3. **Cell Type Affinity Matrix**
   - Integrate the precomputed cell type affinity matrix into the analysis.
   - Explore methods for incorporating affinity information into the VAE or post-hoc analysis.

4. **Evaluation**
   - Define metrics to assess latent space quality (e.g., clustering, separation, biological relevance).
   - Compare results with and without affinity matrix integration.

5. **Results and Visualization**
   - Summarize findings with plots and metrics.
   - Document insights and conclusions.

## Questions to Refine the Plan

- What is the main scientific question or hypothesis?
- What format is the Tabula Sapiens data in?
- Which VAE implementation will be used?
- How will the cell type affinity matrix be integrated?
- What metrics will be used for evaluation?
- What are the expected outputs?
- Will there be comparisons with baselines or alternative methods?
- Who is the intended audience for this repository?


