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



## LOAD MODULES or ENVIRONMENTS  ##
#module load singularity/3.9.4
#module load cutadapt/2.10
module load deeptools


REF=/dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta
THREADS=32

  SRRID=A4_SRR
  STRAIN=A4
  CURR_SRA=$SRRID
  LIB=$STRAIN\_LIB1
  #STRAIN=$STRAIN
  NAME=$STRAIN\_Y1_me3

  R_STR="$(echo @RG\\tID:$CURR_SRA\\tSM:$STRAIN\\tLB:$LIB\\tPL:Illumina)"

  FASTQ_R1_T=/dfs7/grylee/yuhenh3/CUT_tag_experiment/CUT_tag/A4_1-READ1-Sequences.txt_val_1.fq
  FASTQ_R2_T=/dfs7/grylee/yuhenh3/CUT_tag_experiment/CUT_tag/A4_1-READ2-Sequences.txt_val_2.fq

  #bwa index $REF
  bwa mem -R $R_STR -t $THREADS $REF $FASTQ_R1_T $FASTQ_R2_T | samtools sort -@ $THREADS -m 3G -O bam - > $NAME.sorted.bam
  samtools index -@ $THREADS $NAME.sorted.bam
  samtools flagstat -@ $THREADS  $NAME.sorted.bam > $NAME.flagstat.txt

  samtools view -@ 4 -b -q 30 -f 2 $NAME.sorted.bam > $NAME.sorted.q30f2.bam
  samtools index $NAME.sorted.q30f2.bam
  bamCoverage -b $NAME.sorted.q30f2.bam -o $NAME.bedgraph -of bedgraph --numberOfProcessors 32 --extendReads


  SRRID=A4_SRR
  STRAIN=A4
  CURR_SRA=$SRRID
  LIB=$STRAIN\_LIB2
  #STRAIN=$STRAIN
  NAME=$STRAIN\_Y2_me3

  R_STR="$(echo @RG\\tID:$CURR_SRA\\tSM:$STRAIN\\tLB:$LIB\\tPL:Illumina)"

  FASTQ_R1_T=/dfs7/grylee/yuhenh3/CUT_tag_experiment/CUT_tag/A4_2-READ1-Sequences.txt_val_1.fq
  FASTQ_R2_T=/dfs7/grylee/yuhenh3/CUT_tag_experiment/CUT_tag/A4_2-READ2-Sequences.txt_val_2.fq

  #bwa index $REF
  bwa mem -R $R_STR -t $THREADS $REF $FASTQ_R1_T $FASTQ_R2_T | samtools sort -@ $THREADS -m 3G -O bam - > $NAME.sorted.bam
  samtools index -@ $THREADS $NAME.sorted.bam
  samtools flagstat -@ $THREADS  $NAME.sorted.bam > $NAME.flagstat.txt

  samtools view -@ 4 -b -q 30 -f 2 $NAME.sorted.bam > $NAME.sorted.q30f2.bam
  samtools index $NAME.sorted.q30f2.bam
  bamCoverage -b $NAME.sorted.q30f2.bam -o $NAME.bedgraph -of bedgraph --numberOfProcessors 32 --extendReads
