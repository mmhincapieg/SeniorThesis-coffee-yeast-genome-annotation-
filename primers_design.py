import os
import sys
import csv
from collections import defaultdict
from Bio import SeqIO
from Bio.Seq import Seq

# CONFIG
TILE_SIZE = 1000
OVERLAP = 200
PRODUCT_SIZE_RANGE = "950-1050"
PRIMER3_PATH = "primer3_core"  # assumes primer3_core is in your $PATH


def extract_species(record_id):
    # Extract species code from ID: assumes format ULANxxx_something
    return record_id.split("_")[0]


def group_sequences_by_species(records):
    species_dict = defaultdict(list)
    for record in records:
        species = extract_species(record.id)
        species_dict[species].append(record)
    return species_dict


def tile_genome(seq, tile_size=TILE_SIZE, overlap=OVERLAP):
    genome_length = len(seq)
    step = tile_size - overlap
    tiles = []

    for i in range(0, genome_length - tile_size + 1, step):
        tiles.append((i, i + tile_size))

    if tiles[-1][1] < genome_length:
        tiles.append((genome_length - tile_size, genome_length))

    return tiles


def write_primer3_input(seq, tiles, output_file):
    with open(output_file, 'w') as f:
        for i, (start, end) in enumerate(tiles):
            subseq = seq[start:end]
            f.write(f"SEQUENCE_ID=amplicon_{i}\n")
            f.write(f"SEQUENCE_TEMPLATE={subseq}\n")
            f.write("PRIMER_TASK=generic\n")
            f.write("PRIMER_PICK_LEFT_PRIMER=1\n")
            f.write("PRIMER_PICK_RIGHT_PRIMER=1\n")
            f.write("PRIMER_OPT_SIZE=20\n")
            f.write("PRIMER_MIN_SIZE=18\n")
            f.write("PRIMER_MAX_SIZE=25\n")
            f.write("PRIMER_OPT_TM=60.0\n")
            f.write("PRIMER_MIN_TM=57.0\n")
            f.write("PRIMER_MAX_TM=63.0\n")
            f.write(f"PRIMER_PRODUCT_SIZE_RANGE={PRODUCT_SIZE_RANGE}\n")
            f.write("PRIMER_NUM_RETURN=1\n")
            f.write("=\n")


def run_primer3(input_file, output_file):
    print(f"🔬 Running Primer3...")
    ret = os.system(f"{PRIMER3_PATH} < {input_file} > {output_file}")
    if ret != 0:
        print("❌ Primer3 failed. Check that 'primer3_core' is in your PATH.")
        sys.exit(1)


def parse_primer3_output(output_file):
    primers = []
    with open(output_file, 'r') as f:
        block = {}
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line == '=':
                if 'SEQUENCE_ID' in block and 'PRIMER_LEFT_0_SEQUENCE' in block and 'PRIMER_RIGHT_0_SEQUENCE' in block:
                    primers.append((
                        block['SEQUENCE_ID'],
                        block['PRIMER_LEFT_0_SEQUENCE'],
                        block['PRIMER_RIGHT_0_SEQUENCE']
                    ))
                block = {}
            else:
                if '=' in line:
                    key, value = line.split('=', 1)
                    block[key.strip()] = value.strip()
    return primers


def write_primers_to_csv(primers, output_csv):
    with open(output_csv, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Amplicon", "Forward_Primer", "Reverse_Primer"])
        for name, fwd, rev in primers:
            writer.writerow([name, fwd, rev])


def process_species(species, records):
    print(f"\n🧪 Processing species: {species} ({len(records)} ORFs)")
    combined_seq = "".join(str(record.seq) for record in records)
    seq = Seq(combined_seq)

    tiles = tile_genome(seq)
    input_txt = f"{species}_primer3_input.txt"
    output_txt = f"{species}_primer3_output.txt"
    csv_file = f"primers_{species}.csv"

    write_primer3_input(seq, tiles, input_txt)
    run_primer3(input_txt, output_txt)
    primers = parse_primer3_output(output_txt)
    write_primers_to_csv(primers, csv_file)

    print(f"✅ {len(primers)} primer pairs written to {csv_file}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python primers_design_by_species.py your_file.fasta")
        sys.exit(1)

    fasta_file = sys.argv[1]
    records = list(SeqIO.parse(fasta_file, "fasta"))

    if not records:
        print("❌ No sequences found in the FASTA file.")
        sys.exit(1)

    species_dict = group_sequences_by_species(records)

    for species, species_records in species_dict.items():
        process_species(species, species_records)


if __name__ == "__main__":
    main()
