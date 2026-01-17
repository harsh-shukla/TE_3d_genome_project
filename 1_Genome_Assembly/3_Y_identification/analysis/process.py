import re
import sys


fopen=open(sys.argv[1],"r")

fout=open(sys.argv[2],"w")


for line in fopen:
    col1 = re.split("\n",line)
    str_print = col1[0] + "\t" + "ratio" + "\n"
    fout.write(str_print)
    break

for line in fopen:


    cols = re.split("\t|\n",line)

    femcov  = float(cols[5])
    malecov = float(cols[11])


    if femcov==0:
        ratio = -1

    else:
        ratio = malecov/float(femcov)

    col1 = re.split("\n",line)
    str_print = col1[0] + "\t" + str(ratio) + "\n"
    fout.write(str_print)
 
