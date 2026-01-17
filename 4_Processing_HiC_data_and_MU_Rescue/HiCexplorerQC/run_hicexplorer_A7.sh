#!/bin/bash

## Specify the job name
#SBATCH --job-name=ISO1_CCS

## account to charge
#SBATCH -A JJE_LAB

# Define nodes tasks and cpu_per_task
#SBATCH --nodes=1            ## (-N) number of nodes to use
#SBATCH --ntasks=1           ## (-n) number of tasks to launch
#SBATCH --cpus-per-task=6   ## number of cores the job needs

## Specify which queues you want to submit the jobs too
#SBATCH -p standard

# Specify where standard output and error are stored
#SBATCH --error=parsetools.err
#SBATCH --output=parsetools.out

# Pass the current environment variables
#SBATCH --export=ALL

# Go to current working directory
#SBATCH --chdir=.

# Set run limit
#SBATCH -t 2-00:00:00

######## Load all modules needed ###############
source ~/miniconda3/etc/profile.d/conda.sh
conda activate HiCExp
################################################

Rep1=/dfs7/grylee/hgshukla/HiC_Project/A7/sample1/A7_S1_10k.cool
Rep2=/dfs7/grylee/hgshukla/HiC_Project/A7/sample2/A7_S2_10k.cool


hicNormalize --matrices $Rep1 $Rep2 --normalize smallest -o A7_S1_10k.norm.cool A7_S2_10k.norm.cool


hicCorrectMatrix diagnostic_plot --matrix A7_S1_10k.norm.cool -o A7_S1_10k_diagnostic.png
hicCorrectMatrix diagnostic_plot --matrix A7_S2_10k.norm.cool -o A7_S2_10k_diagnostic.png

hicCorrectMatrix correct --matrix A7_S1_10k.norm.cool --correctionMethod ICE --outFileName A7_S1_10k.corrected.cool --filterThreshold -2 2
hicCorrectMatrix correct --matrix A7_S2_10k.norm.cool --correctionMethod ICE --outFileName A7_S2_10k.corrected.cool --filterThreshold -2 2


hicPlotDistVsCounts --matrices A7_S1_10k.corrected.cool A7_S2_10k.corrected.cool -o plot_vs_counts.png
hicPlotDistVsCounts --matrices A7_S1_10k.corrected.cool A7_S2_10k.corrected.cool -o plot_vs_counts.30M.png --maxdepth 30000000





###

#hicCorrelate --log1p --matrices $Rep1 $Rep2 --range 20000:500000 -oh between_matrix_cor_h.png -os between_matrix_cor_s.png
hicCorrelate --log1p --matrices $Rep1 $Rep2 --plotNumbers --range 20000:500000 -oh between_matrix_cor_h.png -os between_matrix_cor_s.png --chromosomes 2L 2R 3L 3R X 4


######## Unload all modules ###################
################################################





