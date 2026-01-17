def find_bet(a, low, high):
    i = bisect.bisect_left(a, low)
    g = bisect.bisect_right(a, high)
    if i != len(a) and g != len(a):
        return a[i:g]
    raise ValueError


import re
import sys
import bisect

repout = open(sys.argv[1],"r")
var_out = open(sys.argv[2],"r") 

boundries={}
boundries['2L']=[125192,22589398]
boundries['2R']=[5655931,24632545]
boundries['3L']=[179653,22918508]
boundries['3R']=[6130578,33968707]
boundries['X']=[180153,23366779]


main_chr=['2L','2R','3L','3R','X']

possible_TE_vars=[]
small_var = {}

for line in var_out:


    cols=re.split("\t|\n",line)

    type = cols[10]
    curr_chr=cols[0]

    try:
        pos_start = int(cols[1])
        pos_end   = int(cols[2])
    except ValueError:
        continue

#    if curr_chr not in main_chr or (pos_start<boundries[curr_chr][0] or pos_start>boundries[curr_chr][1]):
#        continue
    if curr_chr not in main_chr:
        continue

    len_ref = pos_end-pos_start
    if len_ref>1000 and type=="DEL":  # Only considers del greater than 1000 bp (The idea is get private TE insertions in the refernce)

        corresp_chr=cols[5]
        corresp_pos=cols[6]

        curr_rec = [curr_chr,pos_start,pos_end,corresp_chr,corresp_pos]
        possible_TE_vars.append(curr_rec)

    ref=cols[3]
    alt=cols[4]

    if len(ref)<=50 or len(alt)<=50:

        if curr_chr not in small_var:
            small_var[curr_chr]=[]
            small_var[curr_chr].append(pos_start)
        else:
            small_var[curr_chr].append(pos_start)







#print(possible_TE_vars)


for line in repout:


    cols = re.split("\t|\n",line)


    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])
    curr_len=int(cols[5])

    if curr_len<1000:
        continue


    b1=curr_start-500
    b2=curr_start+500

    e1=curr_end-500
    e2=curr_end+500
    #std = (curr_len*10)/100
    #lower_len=curr_len-std
    #upper_len=curr_len+std



    corresponding_pos="-1"
    GT="-1"
    for curr_rec in possible_TE_vars:

        if curr_rec[0]==curr_chr:

            if (curr_rec[1]>=b1 and curr_rec[1]<=b2) and (curr_rec[2]>=e1 and curr_rec[2]<=e2):     # The variant/deletion should be within 100bp of annoated TE start and end

                if curr_rec[3]==curr_chr:
                    corresponding_pos=curr_rec[4]
                    GT="1"
                    break

    if corresponding_pos=="-1":      # did not find any corresponding del record ; try to find if there are any small vars within the TE
        num_recs = len(find_bet(small_var[curr_chr],curr_start+100,curr_end-100))
        if num_recs>0:
            GT="0"


    str_print = line.strip() + "\t" + GT + "\t" + corresponding_pos + "\t" + corresponding_pos
    print(str_print)
