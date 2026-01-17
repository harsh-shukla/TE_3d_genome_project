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
#SBATCH --error=liftoff.err
#SBATCH --output=liftoff.out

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
mamba activate Liftoff

REF=/dfs7/grylee/hgshukla/HiC_Project/A4/RNA_seq/annotation/dmel-all-chromosome-r6.59.fasta
TARGET=/dfs7/grylee/hgshukla/HiC_Project/A7/Reference/a7.asm.bp.p_ctg.ContMitoRem.SCAF.Y_Proc.MT.Repeat.fasta
ANN=/dfs7/grylee/hgshukla/HiC_Project/A4/RNA_seq/annotation/dmel-all-r6.59.MOD.gtf
CHR_MAP=/dfs7/grylee/hgshukla/HiC_Project/A4/RNA_seq/annotation/chr_map.txt

#sed -i 's/\s.*$//' dmel-all-chromosome-r6.59.fasta

liftoff -p 16 -chroms $CHR_MAP -g $ANN -o A7.gff $TARGET $REF


#/data/homezvol1/hgshukla/Softwares/gffread/gffread/gffread -w A7_transcripts.fa -g ../../Reference/a7.asm.bp.p_ctg.ContMitoRem.SCAF.Y_Proc.MT.Repeat.fasta A7.gff

#grep -v "#" A7.gff | awk -F"\t" '{print $9}' | awk -F";" '{print $3","$2}'  | grep "transcript_id" | sort | uniq | sed 's/ gene_symbol //g' | sed 's/ transcript_id //g' |   sed 's/\"//g' > tx2gene.ALL.csv

