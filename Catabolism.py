import os
import sys
import subprocess


def get_reference_fasta(compound_path):
    """Finds the reference FASTA file (_uniprot.fasta) in the given compound folder."""
    fasta_files = [f for f in os.listdir(compound_path) if f.endswith("_uniprot.fasta")]
    if not fasta_files:
        print(f"No reference FASTA found in {compound_path}, skipping...")
        return None
    return os.path.join(compound_path, fasta_files[0])


def run_diamond_blast(query_file, reference_fasta, compound_path):
    """Runs DIAMOND BLAST using the given query file and reference FASTA."""
    try:
        db_name = os.path.join(compound_path, "diamond_db")
        subprocess.run(["diamond", "makedb", "--in", reference_fasta, "-d", db_name], check=True)
        output_file = os.path.join(compound_path, "blast_results.tsv")
        subprocess.run([
            "diamond", "blastx", "-q", query_file, "-d", db_name, "-o", output_file,
            "-f", "6", "qseqid", "qframe", "qstart", "qend", "pident", "ppos", "slen", "length", "stitle", "full_qseq",
            "--subject-cover", "90", "-k", "1"
        ], check=True)
    except subprocess.CalledProcessError:
        print(f"Error processing {compound_path}, skipping...")


def process_all_compounds(main_folder, query_file):
    """Processes all compound folders within the given main folder."""
    for compound in os.listdir(main_folder):
        compound_path = os.path.join(main_folder, compound)
        if not os.path.isdir(compound_path):
            continue
        print(f"Processing: {compound}")
        reference_fasta = get_reference_fasta(compound_path)
        if reference_fasta:
            run_diamond_blast(query_file, reference_fasta, compound_path)
        else:
            print(f"No valid reference found for {compound}, moving to next...")


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 script.py <main_folder> <query_file>")
        sys.exit(1)

    main_folder = sys.argv[1]
    query_file = sys.argv[2]

    if not os.path.isdir(main_folder):
        print(f"Error: {main_folder} does not exist.")
        sys.exit(1)

    process_all_compounds(main_folder, query_file)


if __name__ == "__main__":
    main()
