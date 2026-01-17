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
#SBATCH --error=syri.err
#SBATCH --output=syri.out

# Pass the current environment variables
#SBATCH --export=ALL

# Memory
#SBATCH --mem-per-cpu=3G

# Go to current working directory
#SBATCH --chdir=.


## LOAD MODULES or ENVIRONMENTS  ##
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Syri


syri -c A7_to_A4.paf -r A4forSyri.fasta -q A7forSyri.fasta -F P -f --prefix A7_to_A4 --maxsize 15000



