import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import sys

# Dictionary mapping organism codes to species names
yeast_species = {
    "UNAL103": "Hanseniaspora uvarum",
    "UNAL109": "Starmerella bacillaris",
    "UNAL351": "Starmerella sorbosivorans"}


def read_BLAST(folder_path):
    """
    Reads BLAST results from all .tsv files in the given folder and counts occurrences of each microorganism per compound.
    """
    data = {}

    for compound in os.listdir(folder_path):
        compound_path = os.path.join(folder_path, compound)
        if not os.path.isdir(compound_path):
            continue

        data[compound] = {}

        for file in os.listdir(compound_path):
            if file.endswith("results.tsv"):
                file_path = os.path.join(compound_path, file)
                try:
                    with open(file_path, 'r') as f:
                        for line in f:
                            columns = line.strip().split('\t')
                            if len(columns) < 9:
                                continue

                            organism_code = line[:7]  # Extract first 7 ASCII characters
                            species = yeast_species.get(organism_code, "Unknown")

                            data[compound][species] = data[compound].get(species, 0) + 1
                except Exception as e:
                    print(f"❌ Error reading {file}: {e}")

    if not data:
        print("⚠️ No valid BLAST results found.")
        return pd.DataFrame()

    df = pd.DataFrame.from_dict(data, orient='index').fillna(0).astype(int)
    return df


def plot_heatmap(blast_df, output_file="blast_heatmap"):
    """
    Plots a heatmap of BLAST occurrences per compound.
    """
    if blast_df.empty:
        print("⚠️ No data to plot.")
        return

    try:
        plt.figure(figsize=(12, 8))
        sns.heatmap(blast_df, cmap="Blues",
                    linewidths=0.5,
                    annot=True,
                    fmt=".0f",
                    cbar_kws={'label': 'Occurrences'})
        plt.xticks(rotation=90, fontsize=11)
        plt.yticks(fontsize=11)
        plt.title("Metabolism associated to synthesis of CVOs")
        plt.tight_layout()

        plt.savefig(f'{output_file}..jpg', dpi=300)
        print(f"✅ Heatmap saved as {output_file}.jpg")
        plt.show()

    except Exception as e:
        print(f"❌ Error generating heatmap: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("❌ Usage: python3 Heatmap.py <Metabolism_Category_Folder>")
        sys.exit(1)

    metabolism_folder = sys.argv[1]
    print(f"📂 Processing BLAST results in: {metabolism_folder}")

    blast_df = read_BLAST(metabolism_folder)
    print(f"📊 Final DataFrame Shape: {blast_df.shape}")

    plot_heatmap(blast_df)
