#!/bin/bash

# Interactive script to summarize MicrobeCensus output files

# Prompt for input directory
read -p "Enter the directory path containing *_mc.txt files: " INPUT_DIR

# Prompt for output file name
read -p "Enter the output file name (e.g., mc_summary.txt): " OUTPUT_FILE

# Check if input directory exists
if [ ! -d "$INPUT_DIR" ]; then
    echo "Error: Directory $INPUT_DIR does not exist"
    exit 1
fi

# Write header
echo -e "sample_id\taverage_genome_size\ttotal_bases\tgenome_equivalents" > "$OUTPUT_FILE"

# Process each *_mc.txt file
for file in "$INPUT_DIR"/*_mc.txt; do
    # Check if any files match
    if [ ! -e "$file" ]; then
        echo "No *_mc.txt files found in $INPUT_DIR"
        exit 1
    fi
    
    # Extract sample_id from filename (remove path and _mc.txt suffix)
    sample_id=$(basename "$file" _mc.txt)
    
    # Extract values from the Results section
    avg_genome_size=$(grep "^average_genome_size:" "$file" | awk -F'\t' '{print $2}')
    total_bases=$(grep "^total_bases:" "$file" | awk -F'\t' '{print $2}')
    genome_equiv=$(grep "^genome_equivalents:" "$file" | awk -F'\t' '{print $2}')
    
    # Write to output file
    echo -e "${sample_id}\t${avg_genome_size}\t${total_bases}\t${genome_equiv}" >> "$OUTPUT_FILE"
done

echo "Summary file created: $OUTPUT_FILE"
echo "Total samples processed: $(( $(wc -l < "$OUTPUT_FILE") - 1 ))"
