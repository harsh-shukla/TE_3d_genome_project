
A4S1=../2nd_stage_local_norm/A4_1.LNorm.UU_MU.out
A4S2=../2nd_stage_local_norm/A4_2.LNorm.UU_MU.out
A7S1=../2nd_stage_local_norm/A7_1.LNorm.UU_MU.out
A7S2=../2nd_stage_local_norm/A7_2.LNorm.UU_MU.out

python3 combine_get_Z_score.UU_MU.py $A4S1 $A4S2 $A7S1 $A7S2 > A4_A7.combined.LNorm.Zscore.UU_MU.txt

python3 create_Signficant_file.py A4_A7.combined.LNorm.Zscore.UU_MU.txt 5 0 A4_A7.UU_MU.Zscore.SigFlag.FINAL.txt
