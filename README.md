# Polymorphic 3D Genome Architecture Mediated by Transposable Elements

This repository contains the custom computational pipelines and analysis scripts used in the manuscript **"Polymorphic 3D genome architecture mediated by transposable elements"** by Shukla et al.

The code covers the full workflow from *de novo* genome assembly and TE identification to deep-coverage Hi-C analysis involving a novel multi-mapping read rescue strategy.

## 📂 Repository Structure

The analysis is organized sequentially into numbered folders corresponding to the major steps in the methods:

### `1_Genome_Assembly`
Scripts for generating and curating reference-quality *de novo* assemblies from PacBio HiFi data.
* **1_contig_Asm:** Hifiasm assembly execution.
* **2_Remove_Contamiantion:** BLAST-based filtration of contigs.
* **3_Y_identification:** Identification of Y-linked contigs using male/female coverage ratios.
* **4_Scaffolding:** Scaffolding strategies to organize contigs into chromosome arms.

### `2_Identification_EUPCH_boundary`
* Processing H3K9me3 CUT&Tag data to empirically define Pericentromeric Heterochromatin (PCH) boundaries.

### `3_Identification_polymorphic_TEs`
A comprehensive pipeline to identify and classify Transposable Elements (TEs) and their polymorphisms between strains.
* **Tools used:** RepeatMasker, Minimap2, SyRi, and Wfmash.
* **Key scripts:** Custom Python scripts to combine structural variant calls from multiple aligners and filter for high-confidence TE polymorphisms.

### `4_Processing_HiC_data_and_MU_Rescue`
The core Hi-C processing pipeline, featuring the **Multi-Mapping Rescue Strategy**.
* **1_pairtools:** Standard mapping and parsing using `pairtools`.
* **2_MU_Rescue:** **(Custom Method)** Python scripts to recover "Unique-Multi" (unique euchromatin anchor + multi-mapping heterochromatin anchor) read pairs.
    * `process_MU_recs_for_resuce.py`: Contains logic for doing the actual rescue.
    * `remove_duplicates.MU.py`: Specialized deduplication for multi-mapping pairs.
* **HiCexplorerQC:** Quality control and reproducibility checks using HiCExplorer.

### `5_Estimating_Interaction_Freq`
The novel statistical framework for quantifying 3D interactions between TEs and PCH.
* **1st_stage_norm:** Global normalization to account for library complexity differences between strains.
* **2nd_stage_local_norm:** Local normalization to control for PCH target size and mappability.
* **3_get_Z_Score:** Calculation of Z-scores to identify significant differential interactions between homologous alleles.
* **4_code_for_random_sampling:** Generation of random genomic windows for null distribution testing.

### `6_RNA_Seq_data_analysis`
Scripts linking 3D genome reorganization to gene expression changes.
* **1_annotation_liftover:** Projecting reference annotations to *de novo* assemblies using `Liftoff`.
* **2_RSEM_mapping:** Expression quantification.
* **3_Rank_based_analysis:** Custom rank-based differential expression analysis to handle strain-specific gene dosage and assembly variations.

---

## 🛠️ Dependencies & Requirements

The pipelines rely on the following key bioinformatics tools:
* **Assembly & Genomics:** `hifiasm`, `blast`, `minimap2`, `SyRi`, `wfmash`, `RepeatMasker`, `Liftoff`
* **Hi-C Analysis:** `pairtools`, `cooler`, `HiCExplorer`
* **RNA-seq:** `RSEM`, `STAR` (or equivalent aligner)
* **Scripting:** Python 3 (requires `pandas`, `numpy`, `scipy`) etc, Bash

## 🚀 Usage

Scripts are numbered to indicate the order of operations (e.g., `1_run_mapping.sh` -> `2_process...`). Most directories contain a driver shell script (e.g., `run_*.sh`) that executes the analysis steps or calls the associated Python scripts.

---

## 📄 Citation

If you use this work in your research, please cite:

> Shukla, H.G., Huang, Y., Gao, Z.Y., & Lee, Y.C.G. (in press). Polymorphic 3D genome architecture mediated by transposable elements in *Drosophila*. *Genome Research*. https://doi.org/10.1101/gr.281944.126
