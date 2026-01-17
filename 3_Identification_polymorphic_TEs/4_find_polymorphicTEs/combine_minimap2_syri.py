import re
import sys


fmini = open(sys.argv[1],"r")
fsyri = open(sys.argv[2],"r")


mini_recs=[]
syri_recs=[]

for line in fmini:
    mini_recs.append(line.strip())

for line in fsyri:
    syri_recs.append(line.strip())


len_mini  = len(mini_recs)
len_sysri = len(syri_recs)

if len_mini!=len_sysri:
    print("The files have different number of TE records")
    exit(0)

for i in range(0,len_mini):

    cols1 = re.split("\t",mini_recs[i])

    if cols1[6]=="-1":

        cols2 = re.split("\t",syri_recs[i])

        if cols2[6]!="-1":
            print(syri_recs[i])
        else:
            if cols2[5]=="0" and cols1[5]=="-1":
                print(syri_recs[i])
            else:
                print(mini_recs[i])

    else:
        print(mini_recs[i])
