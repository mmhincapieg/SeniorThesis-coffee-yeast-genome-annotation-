import os
import sys
import pandas as pd

# Ensure script is run with a folder argument
if len(sys.argv) < 2:
    print("❌ Usage: python3 mergin.py <mother_folder>")
    sys.exit(1)

mother_folder = os.path.abspath(sys.argv[1])  # Convert to absolute path

# If the user provides "Catabolism" or "Anabolism" directly, treat it as a valid category
if os.path.basename(mother_folder) in ["Catabolism", "CVOs"]:
    categories = [mother_folder]
else:
    # If they provide "Metabolism/", check for both subfolders
    categories = [os.path.join(mother_folder, folder) for folder in ["CVOs", "Catabolism"] if os.path.isdir(os.path.join(mother_folder, folder))]

if not categories:
    print(f"❌ No valid categories found in: {mother_folder}")
    sys.exit(1)

print(f"🔍 Searching in: {categories}")

all_data = []

for category_path in categories:
    category = os.path.basename(category_path)  # Extract just "Catabolism" or "Anabolism"
    print(f"📂 Checking folder: {category_path}")

    for compound in os.listdir(category_path):
        compound_path = os.path.join(category_path, compound)

        if not os.path.isdir(compound_path):
            print(f"⚠️ Skipping non-folder: {compound_path}")
            continue

        result_file = os.path.join(compound_path, "blast_results.tsv")

        if os.path.exists(result_file):
            try:
                df = pd.read_csv(result_file, sep="\t")
                df['Compound'] = compound
                df['Category'] = category
                all_data.append(df)
                print(f"✅ Loaded: {result_file} - {df.shape[0]} rows, {df.shape[1]} columns")
            except Exception as e:
                print(f"❌ Error reading {result_file}: {e}")
        else:
            print(f"❌ Missing file: {result_file}")

# If data was collected, concatenate it
if all_data:
    full_df = pd.concat(all_data, ignore_index=True)
    print(f"\n📊 Final DataFrame Shape: {full_df.shape}")
else:
    print("❌ No data found!")
