
## these are diffent files . here TEs are in A7 genome and the othe genome is A4
A7S1=../2nd_stage_local_norm/A7_1.LNorm.UU_MU.out
A7S2=../2nd_stage_local_norm/A7_2.LNorm.UU_MU.out
A4S1=../2nd_stage_local_norm/A4_1.LNorm.UU_MU.out
A4S2=../2nd_stage_local_norm/A4_2.LNorm.UU_MU.out

python3 combine_get_Z_score.UU_MU.py $A7S1 $A7S2 $A4S1 $A4S2 > A7_A4.combined.LNorm.Zscore.UU_MU.txt

python3 create_Signficant_file.py A7_A4.combined.LNorm.Zscore.UU_MU.txt 5 0 A7_A4.UU_MU.Zscore.SigFlag.FINAL.txt
