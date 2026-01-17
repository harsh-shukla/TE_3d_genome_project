import re
import sys
import math

f1   = open(sys.argv[1],"r")
ZVAL = float(sys.argv[2])
FC     = float(sys.argv[3])

fout = open(sys.argv[4],"w")

header = "CHR" + "\t" + "START"  + "\t"  + "END" + "\t" + "TE_NAME" + "\t" + "TE_FAM" + "\t" + "LEN" + "\t" + "Z-VAL" + "\t" + "LOG2_FC" + "\t" + "SIGNF" 
fout.write(header)
fout.write("\n")

for line in f1:

    signf=-1
    cols = re.split("\t|\n",line)

    curr_zval = float(cols[10])

    curr_M1      = (float(cols[6])+float(cols[7]))/2
    curr_M2      = (float(cols[8])+float(cols[9]))/2
    curr_log_FC  = math.log2(curr_M1/curr_M2)


    if curr_zval >= ZVAL and curr_log_FC >= FC:
        signf=1
    else:
        signf=0

    curr_print = cols[0] + "\t" + cols[1] + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[10] + "\t" + str(curr_log_FC) + "\t" + str(signf)
    fout.write(curr_print)
    fout.write("\n")
