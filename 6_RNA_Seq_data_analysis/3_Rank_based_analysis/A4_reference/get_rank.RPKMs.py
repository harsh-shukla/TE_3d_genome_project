import re
import sys

f_quant = open(sys.argv[1],"r")
fout = open(sys.argv[2],"w")

gene_list=[]
data_arr=[]

for line in f_quant: ## Intialize the header and data arr

    cols = re.split("\t|\n",line)

    for i in range(1,(len(cols)-1)):
        data_arr.append([])

    fout.write(line)
    break

#print(data_arr)

for line in f_quant:

    cols = re.split("\t|\n",line)

    gene_name = cols[0]
    gene_list.append(gene_name)


    for i in range(1,(len(cols)-1)):
        data_arr[i-1].append([gene_name,float(cols[i])])

#print(data_arr)

data_rank_dic_arr = []

sample_id=0
for each_sample in data_arr:

    each_sample_sorted = sorted(each_sample, key=lambda x: x[1], reverse=True)

    data_rank_dic_arr.append({})

    for i in range(0,len(each_sample_sorted)):
        gene_name = each_sample_sorted[i][0]
        rank      = i+1
        data_rank_dic_arr[sample_id][gene_name] = rank

    sample_id = sample_id + 1

#print(len(data_rank_dic_arr))
#print(data_rank_dic_arr[6])

number_of_samples = len(data_rank_dic_arr)

for each_gene in gene_list:

    str_print = each_gene

    for sample_no in range(0,number_of_samples):
        curr_sample_rank = data_rank_dic_arr[sample_no][each_gene]
        str_print = str_print + "\t" + str(curr_sample_rank)

    fout.write(str_print)
    fout.write("\n")


