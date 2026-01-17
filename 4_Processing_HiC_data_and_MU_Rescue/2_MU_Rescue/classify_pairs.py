import os
import re
import sys
import subprocess


boundries={}
boundries['2L']=[125192,22589398]
boundries['2R']=[5655931,24632545]
boundries['3L']=[179653,22918508]
boundries['3R']=[6130578,33968707]
boundries['X']=[180153,23366779]

e = 0
h = 0
eh = 0

def het(chromosome,coordinates):
    if chromosome in ['2L','3L','X']:
        if (coordinates>=boundries[chromosome][0] and coordinates<=boundries[chromosome][1]):
            return ("EU")
        elif coordinates>boundries[chromosome][1]:
            return ("HET")
        else:
            return("TEL")
    elif chromosome in ['2R','3R']:
        if (coordinates>=boundries[chromosome][0] and coordinates<=boundries[chromosome][1]):
            return ("EU")
        elif coordinates<boundries[chromosome][0]:
            return ("HET")
        else:
            return("TEL")
    elif chromosome in ['mitochondrion_genome']:
        return ("MITO")
    else:
        return ("HET")

pairfile = open(sys.argv[1],'r')         # Open the file in read  mode

fout = open(sys.argv[2],'w')
fcount = open(sys.argv[3],'w')


for line in pairfile:

    if line[0:2]=="##" or line[0:1]=="#":   # Ignore the headers
        fout.write(line)
        continue

    cols = re.split("\t|\n",line)

    if cols[7]=="UU":

        first_chr = cols[1]
        first_pos = int(cols[2])
        second_chr = cols[3]
        second_pos = int(cols[4])


        if (het(first_chr,first_pos)=="HET" and het(second_chr,second_pos)=="HET"):
            str_print = cols[0] + "\t" + cols[1] + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[6] + "\t" + cols[7] + "\t" + cols[8] + "\t" + cols[9]  + "\t" + cols[10] + "\t" + cols[11] + "\t" + "HET-HET" + "\n"
            h+=1
            fout.write(str_print)
        elif (het(first_chr,first_pos)=="HET" and het(second_chr,second_pos)=="EU"):
            str_print = cols[0] + "\t" + cols[1] + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[6] + "\t" + cols[7] + "\t" + cols[8] + "\t" + cols[9]  + "\t" + cols[10] + "\t" + cols[11] + "\t" + "HET-EU" + "\n"
            eh+=1
            fout.write(str_print)
        elif (het(first_chr,first_pos)=="EU" and het(second_chr,second_pos)=="HET"):
            str_print = cols[0] + "\t" + cols[1] + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[6] + "\t" + cols[7] + "\t" + cols[8] + "\t" + cols[9]  + "\t" + cols[10] + "\t" + cols[11] + "\t" + "EU-HET" + "\n"
            eh+=1
            fout.write(str_print)
        elif (het(first_chr,first_pos)=="EU" and het(second_chr,second_pos)=="EU"):
            str_print = cols[0] + "\t" + cols[1] + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[6] + "\t" + cols[7] + "\t" + cols[8] + "\t" + cols[9]  + "\t" + cols[10] + "\t" + cols[11] + "\t" + "EU-EU" + "\n"
            e+=1
            fout.write(str_print)
        else:
            fout.write(line)

    elif cols[7]=="MU":

        first_chr = cols[1]

        if first_chr=="Het":
            str_print = cols[0] + "\t" + cols[1] + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[6] + "\t" + cols[7] + "\t" + cols[8] + "\t" + cols[9]  + "\t" + cols[10] + "\t" + cols[11] + "\t" + "HET-EU" + "\n"
            fout.write(str_print)
        else:
            fout.write(line)

    else:
        print("Pairs other than UU and MU")    


EU = ("EU-EU = " + str(e))
HET = ("HET-HET = " + str(h))
EUHET = ("EU-HET/HET-EU = " + str(eh))
fcount.write(EU + "\n" + HET + "\n" + EUHET)

fout.close()
pairfile.close()
fcount.close()
#fdup.close()
