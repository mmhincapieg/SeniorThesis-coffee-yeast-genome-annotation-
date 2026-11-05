# Coffee Yeast Genome Annotation

Automated gene annotation pipeline for yeast consortia involved in **Colombian coffee fermentation** — developed for my undergraduate thesis at Universidad Nacional de Colombia.

The pipeline annotates genes associated with coffee metabolism by building curated local protein databases, running **DIAMOND** alignments, parsing results into CSV tables, and generating heatmap visualizations.

## Pipeline steps

1. **Local database construction** — curated protein sequences from UniProt for the enzymes reported in KEGG across relevant yeast genera. This was the most critical step: rigorous database curation directly reduced false-positive predictions.
2. **DIAMOND annotation** — DIAMOND-based alignment of predicted proteins against the local databases.
3. **Result parsing** — alignment output processed into structured CSV files with Python.
4. **Visualization** — heatmaps of the annotation results generated from the CSVs.
5. **Manual curation** — every annotation was manually reviewed to verify accuracy.

## Caveats

- UniProt/KEGG reports are heavily biased toward *Saccharomyces cerevisiae*, which can introduce inaccuracies for non-*Saccharomyces* yeast genera.
- Annotation quality depends directly on database curation — see step 1.

## Repository structure

Coffee-yeast-genome-annotation/ ├── README.md ├── .gitattributes ├── Catabolism.py # DIAMOND annotation of catabolism-related genes ├── Heatmap.py # heatmap visualization of annotation results ├── mergin.py # merges parsed results into combined tables ├── Plotting.py # additional plots (annotation summaries) ├── primers_design.py # primer design for phylogenetic/mitochondrial markers ├── Catabolism/ # curated reference gene reports (KEGG/UniProt) └── CVOs/ # curated reference gene reports


## Data availability

Raw sequencing data, intermediate files, and full results are **not included** — the associated manuscript is in preparation. The code and workflow documentation are shared as a learning portfolio.

## Related work

- Thesis poster: ISCB-Latin America SoIBio CCBCOL Conference on Bioinformatics 2024, Medellín.
