#!/bin/bash

# Usage: ./fasta_readlength.sh input.fasta output.tsv
# Format: 
# >gene_name
# SEQUENCE (single line)
if [ $# -ne 2 ]; then
    echo "Usage: $0 <input.fasta> <output.tsv>"
    exit 1
fi

input_file="$1"
output_file="$2"

# Check if input file exists
if [ ! -f "$input_file" ]; then
    echo "Error: Input file '$input_file' not found"
    exit 1
fi

# Use awk to parse FASTA format
awk '
BEGIN {
    print "gene_name\tgene_length"
}
/^>/ {
    # Store gene name (remove the ">")
    gene_name = substr($0, 2)
}
/^[^>]/ {
    # This is a sequence line
    # Clean it and print immediately with the stored gene name
    gsub(/[^A-Za-z]/, "", $0)
    seq_length = length($0)
    print gene_name "\t" seq_length
}' "$input_file" > "$output_file"

echo "Gene names and lengths written to $output_file"