#!/usr/bin/env python3

"""
Calculate RPKG (Reads Per Kilobase Genome) from raw AMR gene counts.
RPKG = raw_counts / (gene_length_kb * genome_equivalents)
"""

import pandas as pd
import sys

def calculate_rpkg(megares_file, amr_matrix_file, mc_summary_file, output_file):
    """
    Calculate RPKG values from raw AMR counts.
    
    Parameters:
    - megares_file: TSV file with gene_name and gene_length columns
    - amr_matrix_file: CSV file with gene_accession and sample counts
    - mc_summary_file: TSV file with sample_id and genome_equivalents
    - output_file: Output CSV file for RPKG values
    """
    
    print("Reading input files...")
    
    # Read megares database (gene lengths)
    megares = pd.read_csv(megares_file, sep='\t')
    print(f"  Loaded {len(megares)} genes from MEGARes database")
    
    # Create dictionary: gene_name -> gene_length
    gene_lengths = dict(zip(megares['gene_name'], megares['gene_length']))
    
    # Read MicrobeCensus summary (genome equivalents)
    mc_summary = pd.read_csv(mc_summary_file, sep='\t')
    print(f"  Loaded {len(mc_summary)} samples from MicrobeCensus summary")
    
    # convert mc_summary['sample_id'] to a string
    mc_summary['sample_id'] = mc_summary['sample_id'].astype(str)
    
    # Create dictionary: sample_id -> genome_equivalents
    genome_equiv = dict(zip(mc_summary['sample_id'], mc_summary['genome_equivalents']))
    
    # Read AMR matrix (raw counts)
    amr_matrix = pd.read_csv(amr_matrix_file)
    print(f"  Loaded AMR matrix with {len(amr_matrix)} genes and {len(amr_matrix.columns)-1} samples")
    
    # Create output dataframe with same structure
    rpkg_matrix = amr_matrix.copy()
    
    # Get sample columns (all columns except the first one with gene names)
    sample_columns = amr_matrix.columns[1:]
    
    print("\nCalculating RPKG values...")
    
    # Track missing data
    missing_genes = set()
    missing_samples = set()
    
    # Calculate RPKG for each gene and sample
    for idx, row in amr_matrix.iterrows():
        gene_name = row['gene_accession']
        
        # Get gene length (in bp, convert to kb)
        if gene_name not in gene_lengths:
            missing_genes.add(gene_name)
            # Set RPKG to 0 for missing genes
            rpkg_matrix.loc[idx, sample_columns] = 0
            continue
        
        gene_length_kb = gene_lengths[gene_name] / 1000.0
        
        # Calculate RPKG for each sample
        for sample in sample_columns:
            if sample not in genome_equiv:
                if sample not in missing_samples:
                    missing_samples.add(sample)
                rpkg_matrix.loc[idx, sample] = 0
                continue
            
            raw_count = row[sample]
            ge = genome_equiv[sample]
            
            # Calculate RPKG
            if gene_length_kb > 0 and ge > 0:
                rpkg_value = raw_count / (gene_length_kb * ge)
                rpkg_matrix.loc[idx, sample] = rpkg_value
            else:
                rpkg_matrix.loc[idx, sample] = 0
    
    # Report any missing data
    if missing_genes:
        print(f"\nWARNING: {len(missing_genes)} genes not found in MEGARes database:")
        print(f"  {', '.join(list(missing_genes)[:5])}{'...' if len(missing_genes) > 5 else ''}")
    
    if missing_samples:
        print(f"\nWARNING: {len(missing_samples)} samples not found in MicrobeCensus summary:")
        print(f"  {', '.join(list(missing_samples)[:5])}{'...' if len(missing_samples) > 5 else ''}")
    
    # Save output
    print(f"\nSaving RPKG matrix to {output_file}...")
    rpkg_matrix.to_csv(output_file, index=False)
    print("Done!")
    
    # Print summary statistics
    print("\nSummary statistics:")
    numeric_cols = rpkg_matrix.select_dtypes(include='number')
    print(f"  Mean RPKG: {numeric_cols.values.mean():.4f}")
    print(f"  Median RPKG: {pd.DataFrame(numeric_cols.values.flatten()).median()[0]:.4f}")
    print(f"  Max RPKG: {numeric_cols.values.max():.4f}")


def main():
    """Main function to get user input and run RPKG calculation."""
    
    print("=" * 60)
    print("RPKG Calculator for AMR Gene Data")
    print("=" * 60)
    print()
    
    # Get input files from user
    megares_file = input("Enter path to MEGARes database file (TSV): ").strip()
    amr_matrix_file = input("Enter path to AMR analytic matrix file (CSV): ").strip()
    mc_summary_file = input("Enter path to MicrobeCensus summary file (TSV): ").strip()
    output_file = input("Enter output file name (CSV): ").strip()
    
    print()
    
    try:
        calculate_rpkg(megares_file, amr_matrix_file, mc_summary_file, output_file)
        print("\n" + "=" * 60)
        print("RPKG calculation completed successfully!")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\nERROR: File not found - {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"\nERROR: Missing required column - {e}")
        print("Please check that your input files have the correct format.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
