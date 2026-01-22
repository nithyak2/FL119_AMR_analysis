# FL119 Yogurt Study - Antimicrobial Resistance Analysis

Analysis of antimicrobial resistance (AMR) genes in yogurt samples from the FL119 study using the AMRplusplus pipeline.

## Overview

This repository contains the configuration, scripts, and analysis code used to process shotgun metagenomic sequencing data through the AMRplusplus pipeline to identify antimicrobial resistance genes.

**Study:** FL119 Yogurt Microbiome Study  

## Pipeline

### AMRplusplus
- **Repository:** https://github.com/Microbial-Ecology-Group/AMRplusplus
- **Version:** v3.0.6
- **Database:** MEGARes v3.00

### Installation

The AMRplusplus pipeline was cloned directly from GitHub with a few modifications:
```bash
# Clone the AMRplusplus repository
git clone https://github.com/Microbial-Ecology-Group/AMRplusplus.git
cd AMRplusplus

# Now we can use the included recipe to make the AMR++ environment
conda env create -f envs/AMR++_env.yaml
# This can take 5-10 mins (or more) depending on your internet speed, computing resources, etc. 

# Once it's completed, activate the environment
conda activate AMR++_env.yaml

# I needed to downgrade NextFlow to get this version to work **my modification**
conda install bioconda::nextflow=24*
```

## Data Location

**Raw sequencing data:**  
`/quobyte/dglemaygrp/BACKED-UP/nkumar/FL119_yogurt/data/regularseq_NOVA1283P/fastq_files/`

**AMRplusplus results:**  
from merged reads: `/quobyte/dglemaygrp/BACKED-UP/nkumar/FL119_yogurt/data/regularseq_NOVA1283P/AMRplusplus/fl119_AMRplusplus_merged_out/`
from paired end reads: `/quobyte/dglemaygrp/BACKED-UP/nkumar/FL119_yogurt/data/regularseq_NOVA1283P/AMRplusplus/fl119_AMRplusplus_out/`

## Running the Pipeline

### Computational Resources

Pipeline was run on UC Davis HPC (Hive cluster) with the following resources:
- **CPUs:** 64
- **Memory:** 600G (might be able to use less, can restart if OOM error occurs)
- **Time limit:** 3 days
- **Partition:** high
- **Runtime:** ~14 hours for ~300 samples

### SLURM Script

The SLURM submission script is located at `scripts/run_AMR++_slurm_fl119.sh`. This script should be directly under the AMRplusplus/ directory when the respository is cloned from the MEG github. 

Key parameters:
- Calls Nextflow to run the AMRplusplus pipeline
- I am using trimmed, QCed, and host-removed reads that I processed separately with this pipeline: https://github.com/nithyak2/lemaylab_metagenomics_pipeline.
- To start the AMR++ pipeline at the restistome step, add flag `--pipeline resistome`

### Execution

1. Navigate to the working directory:
```bash
cd /quobyte/dglemaygrp/BACKED-UP/nkumar/FL119_yogurt/data/regularseq_NOVA1283P/AMRplusplus
```

2. Submit the SLURM job:
```bash
sbatch run_AMR++_slurm_fl119.sh
```

3. Check logs:
```bash
# Standard output
cat logs/fl119_[JOBID].out

# Standard error
cat logs/fl119_[JOBID].err
```

## Repository Structure
```
FL119_AMR_analysis/
├── README.md                          # This file
├── scripts/
│   └── run_AMR++_slurm_fl119_merged.sh      # SLURM submission script for merged reads
│   └── run_AMR++_slurm_fl119.sh      # SLURM submission script for paired end reads
│   └── fasta_readlength.sh      # interactive script to calculate readlengths from database (used MEGARes v3.00)
│   └── calculate_rpkg.py      # interactive script to convert AMR++ result to RPKG. see ../docs/ for filepaths. needs to be run in a conda environment with pandas and sys. I used an environment with MetaPhlAN 4.2.2. But any environment with pandas and sys will work. 
│   └── microbe_census_nk.sh     # SLURM submission script to calculate microbe census.  
│   └── summarize_microbecensus.sh      # interactive script to summarize microbe census. 
├── analysis/
│   └── [Analysis scripts for downstream processing... not done yet.]
├── processed_data/
│   └── Relevent results from AMRplusplus pipeline used for downstream analysis
└── docs/
    └── calculate_RPKG_filepaths.txt     # filepaths used to calculate RPKG
```

## Acknowledgments

AMRplusplus was developed by the Microbial Ecology Group. Please cite their work appropriately when using this pipeline.