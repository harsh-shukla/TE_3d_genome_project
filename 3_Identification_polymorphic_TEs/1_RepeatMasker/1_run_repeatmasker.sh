#!/bin/bash

## Specify the job name
#SBATCH --job-name=RepeatMasker

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=32    ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=rep.err
#SBATCH --output=rep.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory
#SBATCH --chdir=.


## LOAD MODULES or ENVIRONMENTS  ##
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base


SEQ=../referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta
CUSTOM_LIB=/dfs7/grylee/hgshukla/HiC_Project/A6_A7/Assembly/A6/RepeatMasker/Bergman_TE/D_mel_transposon_sequence_set_v10.2.fa

RepeatMasker -pa 8 -s -no_is -nolow -lib $CUSTOM_LIB -dir . $SEQ
