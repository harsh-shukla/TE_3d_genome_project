import re
import sys
from interval import interval, inf, imath
import random
import subprocess

Final_TE_file = open(sys.argv[1],"r")
TE_file       = open(sys.argv[2],"r")
Other_TE_file = open(sys.argv[3],"r")

boundries={}
boundries['2L']=[125192,22589398]
boundries['2R']=[5655931,24632545]
boundries['3L']=[179653,22918508]
boundries['3R']=[6130578,33968707]
boundries['X']=[180153,23366779]

main_chrs = ['2L','2R','3L','3R','X']

#####################################################################################################################

TE_dic={}
TE_dic['2L'] = interval()
TE_dic['2R'] = interval()
TE_dic['3L'] = interval()
TE_dic['3R'] = interval()
TE_dic['X']  = interval()
for line in TE_file:

    cols = re.split("\t|\n",line)
    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])

    TE_dic[curr_chr] = TE_dic[curr_chr] | interval([curr_start,curr_end])

######################################################################################################################

TE_dic_other={}
TE_dic_other['2L'] = interval()
TE_dic_other['2R'] = interval()
TE_dic_other['3L'] = interval()
TE_dic_other['3R'] = interval()
TE_dic_other['X']  = interval()

for line in Other_TE_file:

    cols = re.split("\t|\n",line)
    curr_chr=cols[0]
    curr_start=int(cols[1])
    curr_end=int(cols[2])

    TE_dic_other[curr_chr] = TE_dic_other[curr_chr] | interval([curr_start,curr_end])


######################################################################################################################

chr_TEs={}
chr_TEs['2L'] = interval()
chr_TEs['2R'] = interval()
chr_TEs['3L'] = interval()
chr_TEs['3R'] = interval()
chr_TEs['X']  = interval()
int_len=500000   # 1 MB or 500 kb


for every_chr in main_chrs:

    start = boundries[every_chr][0]
    end   = boundries[every_chr][1]
    finished=False
    i=0

    while not(finished):
         curr_start = start + int_len*i
         curr_end   = start + int_len*(i+1) - 1

         if curr_end <= end:
             chr_TEs[every_chr] = chr_TEs[every_chr] | interval([curr_start,curr_end])
         else:
             chr_TEs[every_chr] = chr_TEs[every_chr] | interval([curr_start,end])
             finished=True
         i = i+1


TE_count={}
TE_count['2L'] = [0] * len(chr_TEs['2L'])
TE_count['2R'] = [0] * len(chr_TEs['2R'])
TE_count['3L'] = [0] * len(chr_TEs['3L'])
TE_count['3R'] = [0] * len(chr_TEs['3R'])
TE_count['X']  = [0] * len(chr_TEs['X'])

for line in Final_TE_file:
    cols = re.split("\t|\n",line)
    curr_chr=cols[0]
    curr_pos=int(cols[1])

    for j in range(0,len(chr_TEs[curr_chr])):

        if (curr_pos in interval(chr_TEs[curr_chr][j])):
            TE_count[curr_chr][j] = TE_count[curr_chr][j] + 1
            break


#####################################################################################################################

fout = open(sys.argv[4],"w")

TE_gen_lst = {}
TE_gen_lst['2L'] = interval()
TE_gen_lst['2R'] = interval()
TE_gen_lst['3L'] = interval()
TE_gen_lst['3R'] = interval()
TE_gen_lst['X']  = interval()

for every_chr in main_chrs:

    num_intervals = len(chr_TEs[every_chr])

    for k in range(0,num_intervals):

        num_TEs = TE_count[every_chr][k]
        interval_start = chr_TEs[every_chr][k][0]
        interval_end   = chr_TEs[every_chr][k][1]

        processed_recs = 0
        while(processed_recs<num_TEs):
    
            curr_gen_pos = random.randint(interval_start,interval_end)
            mapped_pos = -1

            i3 = TE_gen_lst[every_chr] & interval([(curr_gen_pos-10000),(curr_gen_pos+10000)])                 # check if the current random window is not within +-10kb of already generated random windows
            len_i3 = len(i3)
            if len_i3!=0:
                continue

            left  = curr_gen_pos
            right = curr_gen_pos
            i1 = TE_dic[every_chr] & interval([(left-5000),left])
            i2 = TE_dic[every_chr] & interval([right,(right+5000)])
            len_i1 = len(i1)
            len_i2 = len(i2)
            if len_i1!=0 or len_i2!=0:          # check if that particular position is not within/nearby annotated TE in the same genome
                continue
    
    
            command = "samtools faidx /dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta " + str(every_chr) + ":" + str(curr_gen_pos) + "-" + str((curr_gen_pos+1000)) + " > curr_rec.fasta"
            subprocess.Popen(command,shell=True)
            result = subprocess.run(['/data/homezvol1/hgshukla/Softwares/minimap2/minimap2-2.24_x64-linux/minimap2','-ax','map-hifi','/dfs7/grylee/hgshukla/HiC_Project/A7/Reference/a7.asm.bp.p_ctg.ContMitoRem.SCAF.Y_Proc.MT.Repeat.fasta','curr_rec.fasta'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL).stdout.decode('utf-8')
    
            col1 = re.split('\n',result)
            col2 = []
            for i in range(0,len(col1)-1):         # The processing of sam records starts here
                if col1[i][0]!="@":
                    col2.append(col1[i])
    
            if len(col2)==1:
                col3 = re.split("\t",col2[0])
                if col3[2]==every_chr or col3[4]=="60":
                    mapped_pos = int(col3[3])
                else:
                    continue
            else:
                continue
    
            if mapped_pos!=-1:
                left  = mapped_pos
                right = mapped_pos
                i1 = TE_dic_other[every_chr] & interval([(left-5000),left])
                i2 = TE_dic_other[every_chr] & interval([right,(right+5000)])
                len_i1 = len(i1)
                len_i2 = len(i2)
                if len_i1!=0 or len_i2!=0:          # check if the mapped position is not within/nearby annotated TE in the other genome
                     continue
                else:
                    str_print = str(every_chr) + "\t" + str(curr_gen_pos) + "\t" + str(mapped_pos)
                    processed_recs = processed_recs + 1
                    TE_gen_lst[every_chr] = TE_gen_lst[every_chr] | interval([(curr_gen_pos-10000),(curr_gen_pos+10000)])
                    fout.write(str_print)
                    fout.write("\n")
            else:
                print("something is off in the logic")
