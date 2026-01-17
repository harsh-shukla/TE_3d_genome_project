import re
import sys

fpairs = open(sys.argv[1],"r")
fout = open(sys.argv[2],"w")

MIN_MAPQ=30

for line in fpairs:

    if line[0:2]=="##" or line[0:1]=="#":   # Ignore the headers
        fout.write(line)
        continue

    cols = re.split("\t|\n",line)

    if cols[7]=="MU":
        mapq = int(cols[9])
        if mapq >= MIN_MAPQ:
            fout.write(line)

    elif cols[7]=="UU":
        fout.write(line)

    else:
        print("Pairs other than UU and MU")

