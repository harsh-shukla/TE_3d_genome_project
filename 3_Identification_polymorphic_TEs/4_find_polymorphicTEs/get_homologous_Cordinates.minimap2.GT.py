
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
var_vcf = open(sys.argv[2],"r") 

boundries={}
boundries['2L']=[125192,22589398]
boundries['2R']=[5655931,24632545]
boundries['3L']=[179653,22918508]
boundries['3R']=[6130578,33968707]
boundries['X']=[180153,23366779]


main_chr=['2L','2R','3L','3R','X']

MIN_TE_LEN=1000

possible_TE_vars=[]
small_var = {}


for line in var_vcf:

    if line[0]=="#":  # Skip the header
        continue

    cols=re.split("\t|\n",line)

    curr_chr=cols[0]
    pos = int(cols[1])

#    if curr_chr not in main_chr or (pos<boundries[curr_chr][0] or pos>boundries[curr_chr][1]):
#        continue

    if curr_chr not in main_chr:
        continue


    ref=cols[3]
    alt=cols[4]


    if len(ref)>=500:  # Only considers del greater than 1000 bp (The idea is get private TE insertions in the refernce)

        curr_rec = [curr_chr,pos,len(ref),cols[7]]
        possible_TE_vars.append(curr_rec)

    if len(ref)<=50 or len(alt)<=50:

        if curr_chr not in small_var:
            small_var[curr_chr]=[]
            small_var[curr_chr].append(pos)
        else:
            small_var[curr_chr].append(pos)


#print(possible_TE_vars)


for line in repout:


    cols = re.split("\t|\n",line)


    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])
    curr_len=int(cols[5])

    try:
        EU_start = boundries[curr_chr][0]
        EU_end   = boundries[curr_chr][1]
    except KeyError:
        continue


    if (curr_start>EU_start and curr_end<EU_end) and (curr_len>MIN_TE_LEN):

        b1=curr_start-100
        b2=curr_start+100

        std = (curr_len*10)/100
        lower_len=curr_len-std
        upper_len=curr_len+std


        corresponding_pos="-1"
        GT="-1"
        for curr_rec in possible_TE_vars:

            if curr_rec[0]==curr_chr:

                if (curr_rec[1]>=b1 and curr_rec[1]<=b2) and (curr_rec[2]>=lower_len and curr_rec[2]<=upper_len):     # The variant should be within 100bp and within 10% of deltion length

                    col1 = re.split(";|=",curr_rec[3])

                    if col1[1]==curr_chr:
                        corresponding_pos=col1[3]
                        GT="1"
                        break

        if corresponding_pos=="-1":      # did not find any corresponding del record ; try to find if there are any small vars within the TE
            num_recs = len(find_bet(small_var[curr_chr],curr_start+100,curr_end-100))
            if num_recs>0:
                GT="0"

        str_print = line.strip() + "\t" + GT + "\t" + corresponding_pos + "\t" + corresponding_pos
        print(str_print)
