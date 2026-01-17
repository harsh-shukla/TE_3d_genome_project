def find_bet(a, low, high):
    i = bisect.bisect_left(a, low)
    g = bisect.bisect_right(a, high)
    if i != len(a) and g != len(a):
        return a[i:g]
    raise ValueError

import re
import sys
import bisect
from interval import interval, inf, imath

pairfile=open(sys.argv[1],"r")

#local_window=10000
window_size=5000
increment=5000

CHR=sys.argv[2]
EU_start=int(sys.argv[3])
EU_end=int(sys.argv[4])


#print(int(TE_interval[4][1]))
#print(TE_interval)
#f = 489600 in TE_interval
#print(f)

#print("Step 1")

pairs=[]
MU_het_pairs=[]


for line in pairfile:

    if line[0]=="#":  # Ignore the header
        continue 
        
    cols = re.split("\t|\n",line)    
    
    pos1=int(cols[2])
    pos2=int(cols[4])

    if cols[7]=="MU" and  (cols[3]==CHR and pos2>=EU_start and pos2<=EU_end):

        classified=cols[1]        
        if classified=="Het":
            MU_het_pairs.append(pos2)

    if cols[7]=="UU" and ((cols[1]==CHR and pos1>=EU_start and pos1<=EU_end)  or (cols[3]==CHR and pos2>=EU_start and pos2<=EU_end)):

        interaction_type=cols[12]
        curr_rec=[cols[1],pos1,cols[3],pos2,interaction_type]
 
        pairs.append(curr_rec) 

        #print(len(pairs))

#print("read the file")
#print("read the file",file=sys.stderr)

tot=len(pairs)

MU_het_pairs.sort()


#fout=open(sys.argv[3],"w")

for curr_pos in range(EU_start,EU_end-window_size,increment):

    start=curr_pos+1
    end  =curr_pos + window_size

    ## get the UU het pairs
    count_tot=0
    count_het=0
    for i in range(0,tot):    
        if (pairs[i][0]==CHR and pairs[i][1]>=start and pairs[i][1]<=end) or (pairs[i][2]==CHR and pairs[i][3]>=start and pairs[i][3]<=end):        
            count_tot=count_tot+1
            if pairs[i][4]=="EU-HET" or pairs[i][4]=="HET-EU":    
                count_het=count_het+1

    ## get the rescued MU het pairs
    het_MU=len(find_bet(MU_het_pairs,start,end))


    try:
        perc_norm = (float(count_het+het_MU)/(count_tot+het_MU))*100
    except ZeroDivisionError:
        perc_norm = -1

    bet=int((start+end)/2)
    str_print=CHR + "\t" + str(start) + "\t" + str(end) + "\t" + str(bet) + "\t" + str(count_het) + "\t" + str(het_MU) + "\t" + str(count_tot) + "\t" + str(perc_norm)

    print(str_print)
    #fout.write(str_print)
