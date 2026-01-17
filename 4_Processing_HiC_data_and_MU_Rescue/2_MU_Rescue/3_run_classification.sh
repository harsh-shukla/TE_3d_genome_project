#!/bin/bash

## Specify the job name
#SBATCH --job-name=Parl_Assn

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
#SBATCH --mem-per-cpu=3G

# Time
#SBATCH --time=2-00:00:00


# This code classify the pairs into 3 different categories and add it as the last column in the pair file
#  HET-HET
#  HET-EU/EU-HET
#  EU-EU

python3 classify_pairs.py A4_S1.FinalComb.MUmapqF.pairs A4_S1.FinalComb.MUmapqF.CLASSIFIED.pairs EUHET_numbers.txt


# This is the file which is then used for all subsequent analysis
