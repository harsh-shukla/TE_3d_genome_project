import sys
import re

f1 = open(sys.argv[1],"r")

fout = open(sys.argv[2],"w")



main_chr = ['2L','2R','3L','3R','X']

chr_dic = {}

for line in f1:

    cols = re.split("\t|\n",line)

    curr_chr = cols[0]

    if curr_chr not in chr_dic:
        chr_dic[curr_chr]=[]
        chr_dic[curr_chr].append([int(cols[1]),int(cols[2])])
    else:
        chr_dic[curr_chr].append([int(cols[1]),int(cols[2])])


for chr in main_chr:

    lst = chr_dic[chr]
    sorted_lst = sorted(lst, key=lambda x: x[0])

    for i in range(0,len(sorted_lst)):

        str_print = chr + "\t" + str(sorted_lst[i][0]) + "\t" + str(sorted_lst[i][1])
        #print(str_print)
        fout.write(str_print)
        fout.write("\n")

fout.close()
