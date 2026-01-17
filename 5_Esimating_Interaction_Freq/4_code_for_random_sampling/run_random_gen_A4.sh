#!/bin/bash

## Specify the job name
#SBATCH --job-name=Random

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=1   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=assing_Het.%J.err
#SBATCH --output=assing_Het.%J.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory 
#SBATCH --chdir=.

#Memory per core
#SBATCH --mem-per-cpu=6G

# Time
#SBATCH --time=1-00:00:00

######## Load all modules needed ###############
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base
################################################


TE_IF_FILE=../3_get_Z_Score/A4_TEs/A4_A7.combined.LNorm.Zscore.UU_MU.txt
TE_LIST_FILE_SAME=../../3_Identification_polymorphic_TEs/1_RepeatMasker/A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.out
TE_LIST_FILE_OTHER=../../3_Identification_polymorphic_TEs/1_RepeatMasker/A7.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.out


python3 generate_random_pos.A4.py $TE_IF_FILE $TE_LIST_FILE_SAME $TE_LIST_FILE_OTHER A4.random.txt
python3 sort_pos.py A4.random.txt A4.random.SORTED.txt


