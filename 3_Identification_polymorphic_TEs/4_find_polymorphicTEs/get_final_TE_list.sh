


# find the breakpoints and genotype using teh SV calls from two pipelines
python get_homologous_Cordinates.minimap2.GT.py ../1_RepeatMasker/A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.5kCOMB.out ../2_minimap2_paftools_SVcalls/A4_A7.out.vcf > A4_A7.minimap2.GT.txt
python get_homologous_Cordinates.Syri.GT.py ../1_RepeatMasker/A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.5kCOMB.out ../2_wfmash_SyRi_SVcalls/A7_to_A4syri.out > A4_A7.SyRi.GT.txt

# Visualize the outfiles
#awk -F"\t" '{print $1,$2,$3,substr($4,0,40),$6,$7,$8,$9}' A4_A7.minimap2.GT.txt | column -t | less
#awk -F"\t" '{print $1,$2,$3,substr($4,0,40),$6,$7,$8,$9}' A4_A7.SyRi.GT.txt | column -t | less

# combine the records with minimap2 pipeline having higher preference
python combine_minimap2_syri.py A4_A7.minimap2.GT.txt A4_A7.SyRi.GT.txt > A4_A7.Combined.GT.txt


############### Manual intervention to for addressing the 5kb merged TE records #################
#python3 get_homologous_Cordinates.minimap2.GT.py ../A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.out /dfs7/grylee/hgshukla/HiC_Project/A6/sample1/WGA/A4/A4_A6.asm20_225.out.vcf > without_combined.minimap2.GT.txt
#python3 get_homologous_Cordinates.Syri.GT.py ../A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.out /dfs7/grylee/hgshukla/HiC_Project/A6/sample1/WGA/A4/wfmash/A6_to_A4syri.out > without_combined.SyRi.GT.txt

#take care of combined TE's records.. since they might have individual recs in vcf (two seperate variants) and might have SNPs in middle it would classify it as 0 (means it is present in the genome) 
# The file after intervention is becomes the A4_A7.Combined.GT.MOD.txt
##################################################################################################


# remove TEs that overlap TEs in the other genome (A7) here
python3 remove_TEs_basedOnA7.py ../1_RepeatMasker/A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.out A4_A7.Combined.GT.MOD.txt A7.MT.fasta.COMBINED.EU.5kbCOMB.out \ # Input
                                                                          A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.TERem.out A4_A7.Combined.GT.MOD.TERem.txt   # Output



# Finally by filtering on genotype column - where 1 represents the TE is absent in the other genome and we were able to map the breakpoint cordinates in the other genome (the last two columns are breakpoints)
awk -F"\t" '{if($7==1) print $0}' A4_A7.Combined.GT.MOD.TERem.txt | less -S
