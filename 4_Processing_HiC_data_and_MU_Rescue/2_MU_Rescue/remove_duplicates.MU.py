import os
import re
import sys

from Bio import pairwise2
from Bio.Seq import Seq


#pairfile = gzip.open(sys.argv[1],'rt')  # Open the gzip file in read (text ) mode
pairfile = open(sys.argv[1],'r')         # Open the file in read  mode

fout = open(sys.argv[2],"w")
fdup = open(sys.argv[3],"w")

pos_recs_1=[]
pos_recs_2=[]
last_pos=""

for line in pairfile:

    if line[0:2]=="##" or line[0:1]=="#" or line=="\n":   # Ignore the headers
        continue

    cols = re.split("\t|\n",line)
    #curr_rec =  cols[3] + cols[4] + cols[5] + cols[6] + cols[7] + cols[8] + cols[9] + cols[10] + cols[11]      ## Do dup processing

    seq1 = Seq(cols[10])
    seq2 = Seq(cols[11])

    curr_pos =  cols[4]
    is_Dup=False

    if curr_pos==last_pos:

        len_rec = len(pos_recs_1)

        for i in range(0,len_rec):
            score1=max(pairwise2.align.globalms(seq1,pos_recs_1[i],1,-1,-2,-1,score_only=True),pairwise2.align.globalms(seq1.reverse_complement(),pos_recs_1[i],1,-1,-2,-1,score_only=True))
            score2=max(pairwise2.align.globalms(seq2,pos_recs_2[i],1,-1,-2,-1,score_only=True),pairwise2.align.globalms(seq2.reverse_complement(),pos_recs_2[i],1,-1,-2,-1,score_only=True))

            if score1 > 140 and score2 > 140:  ## Is duplicate
                fdup.write(line)
                is_Dup=True
                break

        if not(is_Dup):
            fout.write(line)
            pos_recs_1.append(seq1)
            pos_recs_2.append(seq2)

        last_pos=curr_pos

    else:

        fout.write(line)
        del pos_recs_1[:]
        del pos_recs_2[:]
        pos_recs_1.append(seq1)
        pos_recs_2.append(seq2)

        last_pos=curr_pos


fout.close()
fdup.close()
