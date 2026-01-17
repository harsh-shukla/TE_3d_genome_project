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
#SBATCH --error=find.UU_MU.err
#SBATCH --output=find.UU_MU.out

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


## gets normalize value for 5kb windows upstream and downstream of mapped TE insertion point in the otehr strain


MAPPED=A4_A7.Combined.GT.MOD.TERem.txt

PAIRF1=A7_S1.FinalComb.CLASSIFIED.MUmapqF.pairs

python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF1 2L >  A7_S1.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF1 2R >> A7_S1.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF1 3L >> A7_S1.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF1 3R >> A7_S1.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF1 X  >> A7_S1.mapped.UU_MU.txt


PAIRF2=A7_S2.FinalComb.CLASSIFIED.MUmapqF.pairs

python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF2 2L >  A7_S2.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF2 2R >> A7_S2.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF2 3L >> A7_S2.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF2 3R >> A7_S2.mapped.UU_MU.txt
python3 get_norm_numbers.corresponding.UU_MU.py $MAPPED $PAIRF2 X  >> A7_S2.mapped.UU_MU.txt



