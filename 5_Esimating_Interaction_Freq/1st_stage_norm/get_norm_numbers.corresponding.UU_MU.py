def find_bet(a, low, high):
    i = bisect.bisect_left(a, low)
    g = bisect.bisect_right(a, high)
    return a[i:g]

import re
import sys
import bisect
#from interval import interval, inf, imath

TE_file=open(sys.argv[1],"r")
pairfile=open(sys.argv[2],"r")
CHR=sys.argv[3]



## This should be A7 boundries not A4
boundries={}
boundries['2L']=[222980,22994459]
boundries['2R']=[6078913,25020822]
boundries['3L']=[297701,22929889]
boundries['3R']=[6678939,34889934]
boundries['X']=[200845,23135122]

EU_start=boundries[CHR][0]
EU_end=boundries[CHR][1]
MIN_TE_LEN=1000

TE_list=[]
for line in TE_file:   ## Here TE file is already filtered and finalized

    cols = re.split("\t|\n",line)
    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])

    if curr_chr==CHR:
        TE_list.append([int(cols[7]),int(cols[8]),line.strip()])


#print(int(TE_interval[4][1]))
#print(TE_interval)
#f = 489600 in TE_interval
#print(f)

#print(TE_list)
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

MU_het_pairs.sort()

tot=len(pairs)

#fout=open(sys.argv[3],"w")

#local_window=10000
window_size=5000

for each_loc in TE_list:

    if each_loc[0]==-1:
        str_print=each_loc[2] + "\t" + "0" + "\t" + "0" + "\t" + "0" + "\t" + "-1" + "\t" + "0" + "\t" + "0" + "\t" + "0" + "\t" + "-1" + "\t" + "-1"
        print(str_print)
        continue

    start=each_loc[0] - window_size
    end  =each_loc[0]

    ## get the UU het pairs
    count_tot_1=0
    count_het_1=0
    for i in range(0,tot):
        if (pairs[i][0]==CHR and pairs[i][1]>=start and pairs[i][1]<=end) or (pairs[i][2]==CHR and pairs[i][3]>=start and pairs[i][3]<=end):
            count_tot_1=count_tot_1+1
            if pairs[i][4]=="EU-HET" or pairs[i][4]=="HET-EU":
                count_het_1=count_het_1+1

    ## get the rescued MU het pairs
    het_MU_1=len(find_bet(MU_het_pairs,start,end))

    try:
        perc_norm_1 = (float(count_het_1+het_MU_1)/(count_tot_1+het_MU_1))*100
    except ZeroDivisionError:
        perc_norm_1 = -1

    str_print=each_loc[2] + "\t" + str(count_het_1) + "\t" + str(het_MU_1) + "\t" + str(count_tot_1) + "\t" + str(perc_norm_1)

    #######################################

    start=each_loc[1]
    end  =each_loc[1] + window_size

    ## get the UU het pairs
    count_tot_2=0
    count_het_2=0
    for i in range(0,tot):
        if (pairs[i][0]==CHR and pairs[i][1]>=start and pairs[i][1]<=end) or (pairs[i][2]==CHR and pairs[i][3]>=start and pairs[i][3]<=end):
            count_tot_2=count_tot_2+1
            if pairs[i][4]=="EU-HET" or pairs[i][4]=="HET-EU":
                count_het_2=count_het_2+1

    ## get the rescued MU het pairs
    het_MU_2=len(find_bet(MU_het_pairs,start,end))

    try:
        perc_norm_2 = (float(count_het_2+het_MU_2)/(count_tot_2+het_MU_2))*100
    except ZeroDivisionError:
        perc_norm_2 = -1

    #######################################

    try:
        final_norm = (float(count_het_1+count_het_2+het_MU_1+het_MU_2)/(count_tot_1+count_tot_2+het_MU_1+het_MU_2))*100
    except ZeroDivisionError:
        final_norm = -1

    str_print = str_print + "\t" + str(count_het_2) + "\t" + str(het_MU_2) + "\t" + str(count_tot_2) + "\t" + str(perc_norm_2) + "\t" + str(final_norm)


    print(str_print)
    #fout.write(str_print)
