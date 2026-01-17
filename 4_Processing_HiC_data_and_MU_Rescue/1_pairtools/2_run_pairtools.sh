#!/bin/bash

## Specify the job name
#SBATCH --job-name=ISO1_CCS

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=32   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=parsetools.err
#SBATCH --output=parsetools.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory
#SBATCH --chdir=.

# Set run limit
#SBATCH -t 2-00:00:00

######## Load all modules needed ###############
source ~/miniconda3/etc/profile.d/conda.sh
conda activate pairtools
################################################

pairtools parse -o A4_S1.all.pairs -c /dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta \
  --drop-sam --drop-seq --output-stats A4_S1.all.stats \
  --assembly A4 \
  --add-columns mapq,seq \
  --walks-policy all --nproc-out 8 \
  A4_S1.sam


pairtools sort --nproc 32 -o A4_S1.all.sorted.pairs A4_S1.all.pairs

pairtools dedup \
    --max-mismatch 3 \
    --mark-dups \
    --output A4_S1.all.sorted.dupproc.pairs \
    --output-unmapped A4_S1.all.sorted.dupproc.pairs \
    --output-dups A4_S1.all.sorted.dups.pairs \
    --output-stats A4_S1.dedup.stats \
    A4_S1.all.sorted.pairs

pairtools select --output A4_S1.all.sorted.dupproc.UU_MU.pairs '(pair_type=="UU") or (pair_type=="MU")' A4_S1.all.sorted.dupproc.pairs


######## Unload all modules ###################
################################################





