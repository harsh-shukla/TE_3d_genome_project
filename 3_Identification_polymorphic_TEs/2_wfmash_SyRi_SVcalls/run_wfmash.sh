#!/bin/bash

## Specify the job name
#SBATCH --job-name=Mapping

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=16   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=wfmash.err
#SBATCH --output=wfmash.out

# Pass the current environment variables
#SBATCH --export=ALL

# Memory
#SBATCH --mem-per-cpu=3G

# Go to current working directory
#SBATCH --chdir=.


## LOAD MODULES or ENVIRONMENTS  ##
source ~/miniconda3/etc/profile.d/conda.sh
conda activate wfmash


#QRY=/dfs7/grylee/hgshukla/HiC_Project/A7/Reference/a7.asm.bp.p_ctg.ContMitoRem.SCAF.Y_Proc.MT.fasta
#REF=/dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta

REF=A4.fasta
QRY=A7.fasta

samtools faidx -r main.reg $REF | bgzip -@ 16 -c > A4.fasta.gz
samtools faidx -r main.reg $QRY | bgzip -@ 16 -c > A7.fasta.gz

samtools faidx A4.fasta.gz
samtools faidx A7.fasta.gz

wfmash -s 5k -p 80 -t 16 A4.fasta.gz A7.fasta.gz > A7_to_A4.paf
