#!/bin/bash
#SBATCH --job-name=microbe_census_merged
#SBATCH --time=48:00:00
#SBATCH --mem=128G
#SBATCH --cpus-per-task=8
#SBATCH --array=0-124%10  # N = number of files minus 1
#SBATCH --output=logs/mc_%A_%a.out
#SBATCH --error=logs/mc_%A_%a.err
#SBATCH --account=dglemaygrp

# Script to run MicrobeCensus on merged reads
# Author: Nithya K
# GitHub: https://github.com/snayfach/MicrobeCensus

# Initialize conda for bash shell
eval "$(conda shell.bash hook)"
conda activate census

# File paths
WORKDIR=/quobyte/dglemaygrp/BACKED-UP/nkumar/FL119_yogurt/data/regularseq_NOVA1283P

# Create output directory
mc_outdir_merged=$WORKDIR/step5_MicrobeCensus/merged
mkdir -p $mc_outdir_merged

# Load module
module load pigz

# Get array of files
FILES=(${WORKDIR}/step2_fastp/merged/*.merged.fastq.gz)
file="${FILES[$SLURM_ARRAY_TASK_ID]}"

# Extract sample name (stem)
STEM=$(basename "$file" .merged.fastq.gz)

# Define unzipped file path
file_unzip="${mc_outdir_merged}/${STEM}_temp.fastq"

# Decompress file
echo "Processing: $STEM"
pigz -dc "$file" > "$file_unzip"

# Run MicrobeCensus on merged reads
run_microbe_census.py "$file_unzip" "${mc_outdir_merged}/${STEM}_mc.txt" \
  -l 150 \
  -t 8 \
  -n 100000000

# Clean up temporary unzipped file
rm -f "$file_unzip"

echo "Completed: $STEM"