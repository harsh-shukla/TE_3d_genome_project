#!/bin/bash

## Specify the job name
#SBATCH --job-name=ISO1_CCS

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=4   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=cooler.err
#SBATCH --output=cooler.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory
#SBATCH --chdir=.

# Set run limit
#SBATCH -t 2-00:00:00

######## Load all modules needed ###############
source ~/miniconda3/etc/profile.d/conda.sh
conda activate cooler_hic
################################################

CHROMSIZES_FILE='../../referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta.sizes'
BINSIZE=10000
PAIRS_FILE='A4_S1.all.sorted.dupproc.UU.pairs'              ## file continging only UU pairs
OUTPUT_FILE='A4_S1_10k.cool'

cooler cload pairs -c1 2 -p1 3 -c2 4 -p2 5 $CHROMSIZES_FILE:$BINSIZE $PAIRS_FILE $OUTPUT_FILE

######## Unload all modules ###################
################################################





