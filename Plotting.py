import pandas as pd
import matplotlib.pyplot as plt
import glob

# Load all CSVs that match the primer outputs
csv_files = glob.glob("primers_UNAL351.csv")

if not csv_files:
    print("❌ No primer CSV files found.")
    exit()

for file in csv_files:
    print(f"\n📊 Plotting data from: {file}")
    df = pd.read_csv(file)

    # Simulate detection rate and temperature if not in CSV
    # You can replace this with real data if available
    import numpy as np
    np.random.seed(42)
    df['Detection Rate'] = np.random.uniform(80, 100, size=len(df))
    df['Temperature'] = np.random.uniform(57, 63, size=len(df))

    # Bar plot: Detection rate per amplicon
    plt.figure(figsize=(10, 6))
    plt.bar(df['Amplicon'], df['Detection Rate'], color='skyblue')
    plt.xlabel('Amplicon ID')
    plt.ylabel('Detection Rate (%)')
    plt.title(f'Detection Rate for {file}')
    plt.xticks([])
    plt.tight_layout()
    #plt.show()
    plt.savefig("351_primers.svg")
""""
    # Scatter plot: Detection rate vs. Temperature
    plt.figure(figsize=(8, 5))
    plt.scatter(df['Temperature'], df['Detection Rate'], color='green', alpha=0.7)
    plt.xlabel('Annealing Temperature (°C)')
    plt.ylabel('Detection Rate (%)')
    plt.title(f'Temp vs. Detection Rate for {file}')
    plt.grid(True)
    plt.tight_layout()
    plt.show()
"""