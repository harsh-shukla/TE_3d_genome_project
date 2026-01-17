import re
import sys


TE_file = open(sys.argv[1],"r")
fout    = open(sys.argv[2],"w")

boundries={}
boundries['2L']=[125192,22589398]
boundries['2R']=[5655931,24632545]
boundries['3L']=[179653,22918508]
boundries['3R']=[6130578,33968707]
boundries['X']=[180153,23366779]


MIN_TE_LEN=1000

TE_list=[]
for line in TE_file:

    cols = re.split("\t|\n",line)
    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])

    try:
        EU_start = boundries[curr_chr][0]
        EU_end   = boundries[curr_chr][1]
    except KeyError:
        continue


    if (curr_start>EU_start and curr_end<EU_end) and (curr_end-curr_start>MIN_TE_LEN):
        TE_list.append(line.strip())

chr=""
first_Rec=True

for each_rec in TE_list:

    cols_strip = re.split("\t",each_rec)

    curr_chr=cols_strip[0]
    curr_start=int(cols_strip[1])
    curr_end=int(cols_strip[2])
    curr_feature=cols_strip[3]
    curr_fam=cols_strip[4]

    if curr_chr!=chr:

        if first_Rec:                         # For the first record in the file there is no previous record to write  so ignore
            first_Rec=False
        else:
            str_write = chr + "\t" + str(start) + "\t" + str(end) + "\t" + feature + "\t" + fam + "\t" + str(end-start)
            fout.write(str_write)                                                   # Write the previous record
            fout.write("\n")

        start=curr_start
        end=curr_end
        feature=curr_feature
        chr=curr_chr
        fam=curr_fam

        comb_feature=curr_feature
        comb_fam=curr_fam

    else:

        if (curr_start < (end+5000)):
            comb_feature = comb_feature + "_" + curr_feature
            comb_fam     = comb_fam + "_" + curr_fam
            end=curr_end

        else:
            str_write = chr + "\t" + str(start) + "\t" + str(end) + "\t" + comb_feature + "\t" + comb_fam + "\t" + str(end-start)
            fout.write(str_write)                                                   # Write the previous record
            fout.write("\n")

            start=curr_start
            end=curr_end
            feature=curr_feature
            chr=curr_chr
            fam=curr_fam

            comb_feature=curr_feature
            comb_fam=curr_fam

