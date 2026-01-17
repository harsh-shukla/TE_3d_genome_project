import re
import sys
import numpy as np

a4_f1 = open(sys.argv[1],"r")
a4_f2 = open(sys.argv[2],"r")
a7_f1 = open(sys.argv[3],"r")
a7_f2 = open(sys.argv[4],"r")

MIN_HET_READS=10

a4_s1_recs = []
a4_s2_recs = []
a7_s1_recs = []
a7_s2_recs = []

for line in a4_f1:
    a4_s1_recs.append(line.strip())

for line in a4_f2:
    a4_s2_recs.append(line.strip())

for line in a7_f1:
    a7_s1_recs.append(line.strip())

for line in a7_f2:
    a7_s2_recs.append(line.strip())


len_a4_s1 = len(a4_s1_recs)
len_a4_s2 = len(a4_s2_recs)
len_a7_s1 = len(a7_s1_recs)
len_a7_s2 = len(a7_s2_recs)

is_equal = (len_a4_s1==len_a4_s2) and (len_a4_s2==len_a7_s1) and (len_a7_s1==len_a7_s2)

if not(is_equal):
    print("The files are not equal in length.. Please check... ")
    exit(0)

for i in range(0,len_a4_s1):

    col_a4_s1 = re.split("\t",a4_s1_recs[i])
    if (int(col_a4_s1[6])<MIN_HET_READS) or (int(col_a4_s1[10])<MIN_HET_READS):
        continue
    a4_s1_val = float(col_a4_s1[14])

    col_a4_s2 = re.split("\t",a4_s2_recs[i])
    if (int(col_a4_s2[6])<MIN_HET_READS) or (int(col_a4_s2[10])<MIN_HET_READS):
        continue
    a4_s2_val = float(col_a4_s2[14])


    col_a7_s1 = re.split("\t",a7_s1_recs[i])
    if (int(col_a7_s1[9])<MIN_HET_READS) or (int(col_a7_s1[13])<MIN_HET_READS):
        continue
    a7_s1_val = float(col_a7_s1[17])

    col_a7_s2 = re.split("\t",a7_s2_recs[i])
    if (int(col_a7_s2[9])<MIN_HET_READS) or (int(col_a7_s2[13])<MIN_HET_READS):
        continue
    a7_s2_val = float(col_a7_s2[17])


    A4 = [a4_s1_val,a4_s2_val]
    A7 = [a7_s1_val,a7_s2_val]

    z_score = (np.mean(A4) - np.mean(A7)) / ( np.sqrt((np.var(A4)+np.var(A7))/2) )


    str_print = col_a4_s1[0] + "\t" + col_a4_s1[1] + "\t" + col_a4_s1[2] + "\t" + col_a4_s1[3] + "\t" + col_a4_s1[4] + "\t" + col_a4_s1[5] + "\t" + str(a4_s1_val) + "\t" + str(a4_s2_val) + "\t" + str(a7_s1_val) + "\t" + str(a7_s2_val) + "\t" + str(z_score)
    print(str_print)










