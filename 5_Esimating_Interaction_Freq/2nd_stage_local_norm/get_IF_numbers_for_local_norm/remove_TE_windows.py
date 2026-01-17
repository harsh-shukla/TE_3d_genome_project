import sys
import re
from interval import interval, inf, imath


TE_file=open(sys.argv[1],"r")
norm_file=open(sys.argv[2],"r")


TE_interval={}
TE_interval['2L']=interval()
TE_interval['2R']=interval()
TE_interval['3L']=interval()
TE_interval['3R']=interval()
TE_interval['X']=interval()

for line in TE_file:

    cols = re.split("\t|\n",line)
    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])

    TE_interval[curr_chr] = TE_interval[curr_chr] | interval([curr_start,curr_end])

MIN_NUM_PAIRS_PER_WIN=500
#MIN_NUM_PAIRS_PER_WIN=-1

for line in norm_file:

    cols=re.split("\t|\n",line)

    chr   = cols[0]
    start = int(cols[1])
    end   = int(cols[2])

    inter = len(interval[start,end] & TE_interval[chr])
    if inter!=0:
        continue

    num_pairs = int(cols[6])
    if num_pairs < MIN_NUM_PAIRS_PER_WIN:
        continue

    print(line,end="")
