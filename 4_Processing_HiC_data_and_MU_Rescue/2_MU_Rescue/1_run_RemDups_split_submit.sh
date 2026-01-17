#!/bin/bash

## Specify the job name
#SBATCH --job-name=Mapping

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=4   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=splitting.err
#SBATCH --output=splitting.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory 
#SBATCH --chdir=.

#Memory per core
#SBATCH --mem-per-cpu=6G

# Time
#SBATCH --time=1-00:00:00

###
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base
####

## Seperate the UU and MU pairs - here $1 is "A4_S1.all.sorted.dupproc.pairs" - file containing the UU and MU pairs

awk '{if($1 ~ /^#/) print $0}' $1 > header.pairs
awk -F"\t" '{if($8=="MU") print $0}' $1 > MU.pairs
awk -F"\t" '{if($8=="UU") print $0}' $1 > UU.pairs


## Remove duplicates from MU pairs file
python3 remove_duplicates.MU.py MU.pairs MU.DupRem.pairs MU.dup.pairs


## Spread the rescue work accross 40 jobs 

linecount=$(wc -l MU.DupRem.pairs | awk '{print $1}')
perfileline=$(echo "$linecount / 40" | bc)

split -l $perfileline MU.DupRem.pairs Div.MU.DupRem.pairs.


for f in ./Div.MU.DupRem.pairs.*
do
  sbatch ./run_resuce.sh $f

  #./run_assigning.sh $f
  #echo "Processing $f file..."

done
