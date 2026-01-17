#!/bin/bash

## Specify the job name
#SBATCH --job-name=Mapping

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=40   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=mapping.err
#SBATCH --output=mapping.out

# Pass the current environment variables
#SBATCH --export=ALL

# Memory
#SBATCH --mem-per-cpu=6G

# Go to current working directory
#SBATCH --chdir=.


REF=/dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta

FASTQ_1_R1=/dfs7/grylee/hgshukla/HiC_Project/A4/HiC_Data/A4/S1/nR216-L1-G6-P283-CGATGT-Sequences_R1.fastq.gz
FASTQ_1_R2=/dfs7/grylee/hgshukla/HiC_Project/A4/HiC_Data/A4/S1/nR216-L1-G6-P283-CGATGT-Sequences_R2.fastq.gz

FASTQ_2_R1=/dfs7/grylee/hgshukla/HiC_Project/A4/HiC_Data/A4/S1_2/nR235-L1-G9-P407-CGATGT-Sequences_R1.fastq.gz
FASTQ_2_R2=/dfs7/grylee/hgshukla/HiC_Project/A4/HiC_Data/A4/S1_2/nR235-L1-G9-P407-CGATGT-Sequences_R2.fastq.gz


CURR_SRA=A4_S1
STRAIN=A4
THREADS=40
NAME=A4_S1

R_STR="$(echo @RG\\tID:$CURR_SRA\\tSM:$STRAIN\\tLB:$CURR_SRA\\tPL:Illumina)"

bwa index $REF
bwa mem -SPYq -R $R_STR -t $THREADS $REF <(zcat $FASTQ_1_R1 $FASTQ_2_R1) <(zcat $FASTQ_1_R2 $FASTQ_2_R2) > $NAME.sam

#samtools sort -@ $THREADS -m 6G -O bam $NAME.sam > $NAME.sorted.bam
#samtools index -@ $THREADS $NAME.sorted.bam
#samtools flagstat -@ $THREADS $NAME.sorted.bam > $NAME.flagstat.txt

