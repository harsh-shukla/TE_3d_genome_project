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
#SBATCH --error=hisat2.err
#SBATCH --output=hisat2.out

## Pass the current environment variables
#SBATCH --export=ALL

## Go to current working directory
#SBATCH --chdir=.

## Memory
#SBATCH --mem-per-cpu=3G

# Time
#SBATCH --time=1-00:00:00


## LOAD MODULES or ENVIRONMENTS  ##


REF=/dfs7/grylee/hgshukla/HiC_Project/A4/RNA_seq/annotation/RSEM_index/A4
R1=../A4_1_1.trimmed.fq.gz
R2=../A4_1_2.trimmed.fq.gz

~/Softwares/RSEM/RSEM-1.3.3/rsem-calculate-expression  --strandedness none --num-threads 16 --star --star-output-genome-bam --star-gzipped-read-file --paired-end $R1 $R2 $REF A4_1



