#!/bin/bash

## Specify the job name
#SBATCH --job-name=Hifiasm

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=32    ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=hifiasm.err
#SBATCH --output=hifiasm.out

## Pass the current environment variables
#SBATCH --export=ALL

## Go to current working directory 
#SBATCH --chdir=.

## Request memory
#SBATCH --mem=128G


HIFI_DATA_1=../../../R341-1_A01-barcoded-reads/demultiplex.bc1019--bc1019.hifi_reads.fastq.gz
HIFI_DATA_2=/dfs7/grylee/hgshukla/HiC_Project/A6_A7/LeeG_HiFi_A7/R343-1_A01-hifi-reads/m54284U_230104_212302.hifi_reads.fastq.gz

#/data/homezvol1/hgshukla/Softwares/hifiasm/hifiasm-0.15/hifiasm -o iso1.asm -t 32 $HIFI_DATA

/data/homezvol1/hgshukla/Softwares/hifiasm/hifiasm-0.16.1/hifiasm -o a7.asm -t 32 -l 1 $HIFI_DATA_1 $HIFI_DATA_2
