#!/bin/bash

## Specify the job name
#SBATCH --job-name=Mapping

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=32   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=mapping.225.err
#SBATCH --output=mapping.225.out

# Pass the current environment variables
#SBATCH --export=ALL

# Memory
#SBATCH --mem-per-cpu=6G

# Go to current working directory
#SBATCH --chdir=.


QRY=/dfs7/grylee/hgshukla/HiC_Project/A7/Reference/a7.asm.bp.p_ctg.ContMitoRem.SCAF.Y_Proc.MT.fasta
REF=/dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta


/data/homezvol1/hgshukla/Softwares/minimap2/minimap2-2.25_x64-linux/minimap2 -cx asm20 --cs $REF $QRY | \
 sort -k6,6 -k8,8n | \
 /data/homezvol1/hgshukla/Softwares/minimap2/minimap2-2.25_x64-linux/paftools.js call -f $REF - > A4_A7.out.vcf
