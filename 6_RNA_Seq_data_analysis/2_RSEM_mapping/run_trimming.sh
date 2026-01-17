#!/bin/bash

## Specify the job name
#SBATCH --job-name=Liftoff

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=16    ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=fastp.err
#SBATCH --output=fastp.out

## Pass the current environment variables
#SBATCH --export=ALL

## Go to current working directory
#SBATCH --chdir=.

## Memory
#SBATCH --mem-per-cpu=3G

# Time
#SBATCH --time=1-00:00:00


## LOAD MODULES or ENVIRONMENTS  ##
source ~/miniforge3/etc/profile.d/conda.sh
source ~/miniforge3/etc/profile.d/mamba.sh
mamba activate Fastp

P1=/dfs7/grylee/hgshukla/HiC_Project/Novogene_RNAseq/usftp21.novogene.com/01.RawData/A4_1/A4_1_1.fq.gz
P2=/dfs7/grylee/hgshukla/HiC_Project/Novogene_RNAseq/usftp21.novogene.com/01.RawData/A4_1/A4_1_2.fq.gz

fastp -i $P1 -I $P2 -o A4_1_1.trimmed.fq.gz -O A4_1_2.trimmed.fq.gz --length_required 50 --thread  16
