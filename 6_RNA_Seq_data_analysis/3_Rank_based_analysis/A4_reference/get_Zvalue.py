import re
import sys
import numpy as np

f1_rank_file = open(sys.argv[1],"r")
fout         = open(sys.argv[2],"w")

for line in f1_rank_file:
    str_print = line.strip() + "\t" + "A4_AVG" + "\t" + "A7_AVG" + "\t" +  "Z-value" + "\n"
    fout.write(str_print)
    break

for line in f1_rank_file:

    cols = re.split("\t|\n",line)

    #print(cols)
    gene_name = cols[0]

    a4_1_r = int(cols[1])
    a4_2_r = int(cols[2])
    a4_3_r = int(cols[3])

    a7_1_r = int(cols[5])
    a7_2_r = int(cols[6])
    a7_3_r = int(cols[7])

    A4 = [a4_1_r,a4_2_r,a4_3_r]
    A7 = [a7_1_r,a7_2_r,a7_3_r]

    A4_avg_rank = np.mean(A4)
    A7_avg_rank = np.mean(A7)

    try:
        z_value = (np.mean(A4) - np.mean(A7)) / ( np.sqrt((np.var(A4)+np.var(A7))/2) )
    except RuntimeWarning:
        print(line)

    str_print = line.strip() + "\t" + str(A4_avg_rank) + "\t" + str(A7_avg_rank) + "\t" + str(z_value)
    fout.write(str_print)
    fout.write("\n")
