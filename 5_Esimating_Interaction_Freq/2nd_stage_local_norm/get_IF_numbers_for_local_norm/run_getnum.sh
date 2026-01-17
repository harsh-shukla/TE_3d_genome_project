#!/bin/bash

## Specify the job name
#SBATCH --job-name=Mapping

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=6   ## number of cores the job needs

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
#SBATCH --time=7-00:00:00

###
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base
####

#boundries={}
#boundries['2L']=[125192,22589398]
#boundries['2R']=[5655931,24632545]
#boundries['3L']=[179653,22918508]
#boundries['3R']=[6130578,33968707]
#boundries['X']=[180153,23366779]

F1=A4_S1.FinalComb.MUmapqF.CLASSIFIED.pairs


# Get depth normalized interaction frequency for 5kb windows acrross euchramtic portions of arms (UU+MU)
python3 get_norm_numbers.UU_MU.py $F1 2L 125192 22589398 > A4S1_2L_iso1_perc_norm.out

python3 get_norm_numbers.UU_MU.py $F1 2R 5655931 24632545 > A4S1_2R_iso1_perc_norm.out

python3 get_norm_numbers.UU_MU.py $F1 3L 179653 22918508 > A4S1_3L_iso1_perc_norm.out

python3 get_norm_numbers.UU_MU.py $F1 3R 6130578 33968707 > A4S1_3R_iso1_perc_norm.out

python3 get_norm_numbers.UU_MU.py $F1 X 180153 23366779 > A4S1_X_iso1_perc_norm.out

#######################


cat A4S1_2L_iso1_perc_norm.out A4S1_2R_iso1_perc_norm.out A4S1_3L_iso1_perc_norm.out A4S1_3R_iso1_perc_norm.out A4S1_X_iso1_perc_norm.out > A4S1.combined.perc_norm.out      # combine all the arms together
python remove_TE_windows.py ../../TE_final/A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.out A4S1.combined.perc_norm.out > A4S1.combined.perc_norm.TE_Rem.out             # removes windows that overlap with TEs

