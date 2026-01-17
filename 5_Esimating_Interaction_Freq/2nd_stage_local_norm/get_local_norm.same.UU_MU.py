import re
import sys
import statistics

fS1 = open(sys.argv[1],"r")    # Rep1 - Orignal file having TEs and the corresponding non-normalized windows on left and right
fS2 = open(sys.argv[2],"r")    # Rep2 - Orignal file having TEs and the corresponding non-normalized windows on left and right
fO1 = open(sys.argv[3],"r")    # Rep1 - Mapped file in other genome  and the corresponding non-normalized windows on left and right
fO2 = open(sys.argv[4],"r")    # Rep2 - Mapped file in other genome  and the corresponding non-normalized windows on left and right

f_same_1  = open(sys.argv[5],"r")  # Normlaized values for entire euchroamtin in Rep1 of the strain containing TEs
f_same_2  = open(sys.argv[6],"r")  # Normlaized values for entire euchroamtin in Rep2 of the strain containing TEs
f_other_1 = open(sys.argv[7],"r")  # Normlaized values for entire euchroamtin in Rep1 of the other strain
f_other_2 = open(sys.argv[8],"r")  # Normlaized values for entire euchroamtin in Rep2 of the other strain

######################################################  Process the norm out files and derive scaing factors for each TE   ##################################################

TE_keys           =   []
Genomic_cords_dic =   {}

for line in fO1:                                  ## Get the genomic cordinates in both genomes

    cols = re.split("\t|\n",line)

    chr      =  cols[0]
    start    =  cols[1]
    end      =  cols[2]
    map_pos1 =  cols[7]
    map_pos2 =  cols[8]

    if map_pos1 == "-1" or map_pos2 == "-1":
        continue

    curr_TE_key     = chr + "_" + start + "_" + end
    curr_posistions = [int(start),int(end),int(map_pos1),int(map_pos2)]

    TE_keys.append(curr_TE_key)
    Genomic_cords_dic[curr_TE_key] = curr_posistions

fO1.seek(0)


#########################

tot_win  = 50 # 50 5kb windows - 250kb
skip_win =  4 # skip the immediate 4 5kb windows - 20 kb

fs1_scaling_factor_dic={}
fs2_scaling_factor_dic={}
fo1_scaling_factor_dic={}
fo2_scaling_factor_dic={}


for each_TE in TE_keys:

    cols = re.split("_",each_TE)

    print(each_TE)
    TE_chr   = cols[0]

    # Processing same replicate 1
    TE_start = Genomic_cords_dic[each_TE][0]
    TE_end   = Genomic_cords_dic[each_TE][1]

    t_arr=[]
    flag=0
    counter=0
    for line in f_same_1:

        col1         = re.split("\t|\n",line)
        curr_chr     = col1[0]

        if curr_chr==TE_chr:

            curr_w_start = int(col1[1])
            curr_w_end   = int(col1[2])
            curr_norm    = float(col1[7])

            if curr_w_end < TE_start:             # processing windows left to TE start
                t_arr.append(curr_norm)

            elif curr_w_start > TE_end:           # processing windows right to TE start

                if flag==0:                                    # processing 1st window right to TE start
                    fs1_arr=t_arr[-tot_win:-skip_win]                                        # take the last 50 windows out of which skip the last 4 windows
                    flag = -1
                    print(len(fs1_arr))

                else:
                    if counter > skip_win:                   # skip the first 4 windows on the right
                        fs1_arr.append(curr_norm)

                        if counter >= tot_win:
                            break

                counter = counter + 1

            else:
                print("Should'nt have executed this part",curr_w_start,curr_w_end,TE_start,TE_end)


    del t_arr
    median_val_1 = statistics.median(fs1_arr)
    print(len(fs1_arr))
    print(median_val_1)

    # Processing same Replicate 2
    TE_start = Genomic_cords_dic[each_TE][0]
    TE_end   = Genomic_cords_dic[each_TE][1]

    t_arr=[]
    flag=0
    counter=0
    for line in f_same_2:

        col1         = re.split("\t|\n",line)
        curr_chr     = col1[0]

        if curr_chr==TE_chr:

            curr_w_start = int(col1[1])
            curr_w_end   = int(col1[2])
            curr_norm    = float(col1[7])

            if curr_w_end < TE_start:             # processing windows left to TE start
                t_arr.append(curr_norm)

            elif curr_w_start > TE_end:           # processing windows right to TE start

                if flag==0:                                    # processing 1st window right to TE start
                    fs2_arr=t_arr[-tot_win:-skip_win]                                        # take the last 50 windows out of which skip the last 4 windows
                    flag = -1
                    print(len(fs2_arr))

                else:
                    if counter > skip_win:                   # skip the first 4 windows on the right
                        fs2_arr.append(curr_norm)

                        if counter >= tot_win:
                            break

                counter = counter + 1

            else:
                print("Should'nt have executed this part",curr_w_start,curr_w_end,TE_start,TE_end)


    del t_arr
    median_val_2 = statistics.median(fs2_arr)
    print(len(fs2_arr))
    print(median_val_2)

    # Processing other replicate 1
    TE_start = Genomic_cords_dic[each_TE][2]
    TE_end   = Genomic_cords_dic[each_TE][3]

    t_arr=[]
    flag=0
    counter=0
    for line in f_other_1:

        col1         = re.split("\t|\n",line)
        curr_chr     = col1[0]

        if curr_chr==TE_chr:

            curr_w_start = int(col1[1])
            curr_w_end   = int(col1[2])
            curr_norm    = float(col1[7])

            if curr_w_end < TE_start:             # processing windows left to TE start
                t_arr.append(curr_norm)

            elif curr_w_start > TE_end:           # processing windows right to TE start

                if flag==0:                                    # processing 1st window right to TE start
                    fo1_arr=t_arr[-tot_win:-skip_win]                                        # take the last 50 windows out of which skip the last 4 windows
                    flag = -1
                    print(len(fo1_arr))

                else:
                    if counter > skip_win:                   # skip the first 4 windows on the right
                        fo1_arr.append(curr_norm)

                        if counter >= tot_win:
                            break

                counter = counter + 1

            else:
                pass ## will execute for window that has the particular mapped position within it - ignore


    del t_arr
    median_val_3 = statistics.median(fo1_arr)
    print(len(fo1_arr))
    print(median_val_3)

    # Processing other replicate 2
    TE_start = Genomic_cords_dic[each_TE][2]
    TE_end   = Genomic_cords_dic[each_TE][3]

    t_arr=[]
    flag=0
    counter=0
    for line in f_other_2:

        col1         = re.split("\t|\n",line)
        curr_chr     = col1[0]

        if curr_chr==TE_chr:

            curr_w_start = int(col1[1])
            curr_w_end   = int(col1[2])
            curr_norm    = float(col1[7])

            if curr_w_end < TE_start:             # processing windows left to TE start
                t_arr.append(curr_norm)

            elif curr_w_start > TE_end:           # processing windows right to TE start

                if flag==0:                                    # processing 1st window right to TE start
                    fo2_arr=t_arr[-tot_win:-skip_win]                                        # take the last 50 windows out of which skip the last 4 windows
                    flag = -1
                    print(len(fo2_arr))

                else:
                    if counter > skip_win:                   # skip the first 4 windows on the right
                        fo2_arr.append(curr_norm)

                        if counter >= tot_win:
                            break

                counter = counter + 1

            else:
                pass ## will execute for window that has the particular mapped position within it - ignore


    del t_arr
    median_val_4 = statistics.median(fo2_arr)
    print(len(fo2_arr))
    print(median_val_4)

    min_value = min([median_val_1,median_val_2,median_val_3,median_val_4])

    fs1_scaling_factor_dic[each_TE] = min_value/float(median_val_1)
    fs2_scaling_factor_dic[each_TE] = min_value/float(median_val_2)
    fo1_scaling_factor_dic[each_TE] = min_value/float(median_val_3)
    fo2_scaling_factor_dic[each_TE] = min_value/float(median_val_4)
    print(fs1_scaling_factor_dic[each_TE],fs2_scaling_factor_dic[each_TE],fo1_scaling_factor_dic[each_TE],fo2_scaling_factor_dic[each_TE],"\n")

    f_same_1.seek(0)
    f_same_2.seek(0)
    f_other_1.seek(0)
    f_other_2.seek(0)


######################################################  Write new modified local normlaized files   ##################################################

#fS1 = open(sys.argv[1],"r")    # Rep1 - Orignal file having TEs and the corresponding non-normalized windows on left and right
#fS2 = open(sys.argv[2],"r")    # Rep2 - Orignal file having TEs and the corresponding non-normalized windows on left and right
#fO1 = open(sys.argv[3],"r")    # Rep1 - Mapped file in other genome  and the corresponding non-normalized windows on left and right
#fO2 = open(sys.argv[4],"r")    # Rep2 - Mapped file in other genome  and the corresponding non-normalized windows on left and right

fout_S1 = open(sys.argv[9],"w")
fout_S2 = open(sys.argv[10],"w")
fout_O1 = open(sys.argv[11],"w")
fout_O2 = open(sys.argv[12],"w")

for line in fS1:

    cols = re.split("\t|\n",line)

    chr     = cols[0]
    start   = cols[1]
    end     = cols[2]
    TE_name = cols[3]
    TE_fam  = cols[4]
    TE_len  = cols[5]
    col6    = cols[6]
    col7    = cols[7]
    col8    = cols[8]
    n_left  = float(cols[9])
    col10   = cols[10]
    col11   = cols[11]
    col12   = cols[12]
    n_right = float(cols[13])
    n_comb  = float(cols[14])

    scaling_factor=-1
    TE_key = chr + "_" + start + "_" + end
    try:
        scaling_factor = fs1_scaling_factor_dic[TE_key]
    except KeyError:
        continue

    if n_left==-1:
        n_left_mod = -1
    else:
        n_left_mod = n_left*scaling_factor

    if n_right==-1:
        n_right_mod = -1
    else:
        n_right_mod = n_right*scaling_factor

    if n_comb==-1:
        n_comb = -1
    else:
        n_comb_mod = n_comb*scaling_factor

    str_print = chr + "\t" + start + "\t" + end + "\t" + TE_name + "\t" + TE_fam + "\t" + TE_len + "\t" + col6 + "\t" + col7 + "\t" + col8 + "\t" + str(n_left_mod) + "\t" + col10 + "\t" + col11 + "\t" + col12 + "\t" + str(n_right_mod) + "\t" + str(n_comb_mod)
    fout_S1.write(str_print)
    fout_S1.write("\n")


for line in fS2:

    cols = re.split("\t|\n",line)

    chr     = cols[0]
    start   = cols[1]
    end     = cols[2]
    TE_name = cols[3]
    TE_fam  = cols[4]
    TE_len  = cols[5]
    col6    = cols[6]
    col7    = cols[7]
    col8    = cols[8]
    n_left  = float(cols[9])
    col10   = cols[10]
    col11   = cols[11]
    col12   = cols[12]
    n_right = float(cols[13])
    n_comb  = float(cols[14])

    scaling_factor=-1
    TE_key = chr + "_" + start + "_" + end
    try:
        scaling_factor = fs2_scaling_factor_dic[TE_key]
    except KeyError:
        continue

    if n_left==-1:
        n_left_mod = -1
    else:
        n_left_mod = n_left*scaling_factor

    if n_right==-1:
        n_right_mod = -1
    else:
        n_right_mod = n_right*scaling_factor

    if n_comb==-1:
        n_comb = -1
    else:
        n_comb_mod = n_comb*scaling_factor

    str_print = chr + "\t" + start + "\t" + end + "\t" + TE_name + "\t" + TE_fam + "\t" + TE_len + "\t" + col6 + "\t" + col7 + "\t" + col8 + "\t" + str(n_left_mod) + "\t" + col10 + "\t" + col11 + "\t" + col12 + "\t" + str(n_right_mod) + "\t" + str(n_comb_mod)
    fout_S2.write(str_print)
    fout_S2.write("\n")


for line in fO1:

    cols = re.split("\t|\n",line)

    chr      =  cols[0]
    start    =  cols[1]
    end      =  cols[2]
    TE_name  =  cols[3]
    TE_fam   =  cols[4]
    TE_len   =  cols[5]
    TE_pre   =  cols[6]
    map_pos1 =  cols[7]
    map_pos2 =  cols[8]
    col9     =  cols[9]
    col10    =  cols[10]
    col11    =  cols[11]
    n_left   =  float(cols[12])
    col13    =  cols[13]
    col14    =  cols[14]
    col15    =  cols[15]
    n_right  =  float(cols[16])
    n_comb   =  float(cols[17])

    scaling_factor=-1
    TE_key = chr + "_" + start + "_" + end
    try:
        scaling_factor = fo1_scaling_factor_dic[TE_key]
    except KeyError:
        continue

    if n_left==-1:
        n_left_mod = -1
    else:
        n_left_mod = n_left*scaling_factor

    if n_right==-1:
        n_right_mod = -1
    else:
        n_right_mod = n_right*scaling_factor

    if n_comb==-1:
        n_comb = -1
    else:
        n_comb_mod = n_comb*scaling_factor

    str_print = chr + "\t" + start + "\t" + end + "\t" + TE_name + "\t" + TE_fam + "\t" + TE_len + "\t" + TE_pre + "\t" + map_pos1 + "\t" + map_pos2 + "\t" + col9 + "\t" + col10 + "\t" + col11 + "\t" + str(n_left_mod) + "\t" + col13 + "\t" + col14 + "\t" + col15 + "\t" + str(n_right_mod) + "\t" + str(n_comb_mod)
    fout_O1.write(str_print)
    fout_O1.write("\n")


for line in fO2:

    cols = re.split("\t|\n",line)

    chr      =  cols[0]
    start    =  cols[1]
    end      =  cols[2]
    TE_name  =  cols[3]
    TE_fam   =  cols[4]
    TE_len   =  cols[5]
    TE_pre   =  cols[6]
    map_pos1 =  cols[7]
    map_pos2 =  cols[8]
    col9     =  cols[9]
    col10    =  cols[10]
    col11    =  cols[11]
    n_left   =  float(cols[12])
    col13    =  cols[13]
    col14    =  cols[14]
    col15    =  cols[15]
    n_right  =  float(cols[16])
    n_comb   =  float(cols[17])

    scaling_factor=-1
    TE_key = chr + "_" + start + "_" + end
    try:
        scaling_factor = fo2_scaling_factor_dic[TE_key]
    except KeyError:
        continue

    if n_left==-1:
        n_left_mod = -1
    else:
        n_left_mod = n_left*scaling_factor

    if n_right==-1:
        n_right_mod = -1
    else:
        n_right_mod = n_right*scaling_factor

    if n_comb==-1:
        n_comb = -1
    else:
        n_comb_mod = n_comb*scaling_factor

    str_print = chr + "\t" + start + "\t" + end + "\t" + TE_name + "\t" + TE_fam + "\t" + TE_len + "\t" + TE_pre + "\t" + map_pos1 + "\t" + map_pos2 + "\t" + col9 + "\t" + col10 + "\t" + col11 + "\t" + str(n_left_mod) + "\t" + col13 + "\t" + col14 + "\t" + col15 + "\t" + str(n_right_mod) + "\t" + str(n_comb_mod)
    fout_O2.write(str_print)
    fout_O2.write("\n")
