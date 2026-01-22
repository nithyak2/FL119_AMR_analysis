#!/bin/bash
#SBATCH -J AMR++ -t 72:00:00 -p high --mem=500G --nodes=1 --ntasks=8 --cpus-per-task=8
#SBATCH --account dglemaygrp
#SBATCH --output=logs/fl119_merged_%j.out
#SBATCH --error=logs/fl119_merged_%j.err

# Remember to change the "maxForks" parameter in the config file that you are using. This corresponds with "--ntasks" 
# to control how many jobs are submitted at once. The "--threads" argument should also match the --cpus-per-task to 
# fully utlize the available computing resources.

source ~/.bashrc
# created from instructions in the read me
conda activate AMR++_env  

nextflow run main_AMR++.nf --threads 8 --pipeline resistome \
--reads "/quobyte/dglemaygrp/BACKED-UP/nkumar/FL119_yogurt/data/regularseq_NOVA1283P/step2_fastp/merged/*.merged.fastq.gz" \
--output "fl119_AMRplusplus_merged_out" -resume

