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
#SBATCH --time=2-00:00:00

###
#source ~/miniconda3/etc/profile.d/conda.sh
#conda activate base
####

## gets normalize value for 5kb windows upstream and downstream of TE boundary


PAIRFILE_1=A4_S1.FinalComb.MUmapqF.CLASSIFIED.pairs                                                                                                                # final filtered pair file
REPOUT=/dfs7/grylee/hgshukla/HiC_Project/A4/sample1/UU_minmapq_0/code_process_UU_MU_parallel/TE_final/A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.TERem.out     # TE annotation file

python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_1 2L >  A4_S1.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_1 2R >> A4_S1.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_1 3L >> A4_S1.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_1 3R >> A4_S1.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_1 X  >> A4_S1.norm_1.MU_UU.out

PAIRFILE_2=A4_S2.FinalComb.MUmapqF.CLASSIFIED.pairs

python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_2 2L >  A4_S2.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_2 2R >> A4_S2.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_2 3L >> A4_S2.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_2 3R >> A4_S2.norm_1.MU_UU.out
python3 get_norm_numbers.TE_only.UU_MU.py $REPOUT $PAIRFILE_2 X  >> A4_S2.norm_1.MU_UU.out




