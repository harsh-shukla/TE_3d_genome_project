import re
import sys

flist = open(sys.argv[1],"r")

sample_name=[]
list_of_genes = []
all_data = []
MIN_COUNT=0.00

file_no=0
for line in flist:

    file_name = line.strip()

    col1 =  re.split("\/",file_name)
    col2 =  re.split("\.",col1[-1])
    curr_sample_name =   col2[0]

    all_data.append([])
    sample_name.append(curr_sample_name)

    curr_file_desc = open(file_name,"r")

    for each_rec in curr_file_desc:
        break
    for each_rec in curr_file_desc:
        cols = re.split("\t|\n",each_rec)
        #print(cols)
        gene_name = cols[0]
        count     = float(cols[4])
        RPKM      = cols[6]

        if count >= MIN_COUNT:
            all_data[file_no].append(cols[6])
        else:
            all_data[file_no].append("NA")

        if file_no==0:
            list_of_genes.append(gene_name)

    file_no = file_no + 1
    curr_file_desc.close()

flist.close()

#print(all_data)
#print(list_of_genes)
#print(sample_name)

fout = open(sys.argv[2],"w")

header = "gene_name"
for j in range(0,len(sample_name)):
    header = header + "\t" + sample_name[j]
header = header + "\n"
fout.write(header)

MIN_RPKM=0.00

ignore_list = ['asRNA','hpRNA','lncRNA','mRNA-cap','pre-rRNA','scaRNA','sisRNA','sncRNA','snoRNA','snRNA','mir']


for i in range(0,len(list_of_genes)):

    gene_name = list_of_genes[i]
    str_print = gene_name
    #print(str_print)

    ignore=False
    for categ in ignore_list:
        if categ in gene_name:
            ignore=True
            break

    flag=0
    for j in range(0,len(all_data)):
        #print(all_data)
        str_print = str_print + "\t" + all_data[j][i]
        if float(all_data[j][i])>MIN_RPKM:
            flag=1

    if flag==1 and ignore==False:
        str_print = str_print + "\n"
        fout.write(str_print)
    else:
        pass
