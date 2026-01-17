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
#SBATCH --time=7-00:00:00


python3 process_MU_recs_for_resuce.py $1 $1.output   # This code does the actual resuce. It replaces "!" (2nd Column) in the pairfile for MU records with "Het" if resuce occurs.
