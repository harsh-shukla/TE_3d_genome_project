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
#SBATCH --error=mapping.err
#SBATCH --output=mapping.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory 
#SBATCH --chdir=.


REF=/dfs7/grylee/hgshukla/HiC_Project/A6_A7/Assembly/A7/combined/bwa_ref/a7.asm.bp.p_ctg.ContMitoRem.Scaf.fasta
FASTQ_R1=/dfs7/jje/hgshukla/HiFi_Subreads/ISO1/CCS_Gen_6/Assembly/Hifiasm_15_2/Y_covergae/female/SRR6399449_1.fastq.gz
FASTQ_R2=/dfs7/jje/hgshukla/HiFi_Subreads/ISO1/CCS_Gen_6/Assembly/Hifiasm_15_2/Y_covergae/female/SRR6399449_2.fastq.gz
CURR_SRA=SRR6399449
STRAIN=A6F
THREADS=32
NAME=A6fem

R_STR="$(echo @RG\\tID:$CURR_SRA\\tSM:$STRAIN\\tLB:$CURR_SRA\\tPL:Illumina)" 

bwa index $REF
bwa mem -R $R_STR -t $THREADS $REF $FASTQ_R1 $FASTQ_R2 | samtools sort -@ $THREADS -m 2G -O bam - > $NAME.sorted.bam
samtools index -@ $THREADS $NAME.sorted.bam
samtools flagstat -@ $THREADS  $NAME.sorted.bam > $NAME.flagstat.txt

samtools coverage -q 20 $NAME.sorted.bam > female.coverage
samtools coverage $NAME.sorted.bam > female.q0.coverage
