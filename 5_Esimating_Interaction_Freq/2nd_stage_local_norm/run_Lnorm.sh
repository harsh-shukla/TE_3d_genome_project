
FS1=../1st_stage_norm/A4_S1.norm_1.MU_UU.out
FS2=../1st_stage_norm/A4_S2.norm_1.MU_UU.out
FO1=../1st_stage_norm/A7_S1.norm_1.MU_UU.out
FO2=../1st_stage_norm/A7_S2.norm_1.MU_UU.out

F_same_1=./get_IF_numbers_for_local_norm/A4S1.combined.perc_norm.TE_Rem.out
F_same_2=./get_IF_numbers_for_local_norm/A4S2.combined.perc_norm.TE_Rem.out
F_other_1=./get_IF_numbers_for_local_norm/A7S1.combined.perc_norm.TE_Rem.out
F_other_2=./get_IF_numbers_for_local_norm/A7S2.combined.perc_norm.TE_Rem.out

python3 get_local_norm.same.UU_MU.py $FS1 $FS2 $FO1 $FO2 $F_same_1 $F_same_2 $F_other_1 $F_other_2 A4_1.LNorm.UU_MU.out A4_2.LNorm.UU_MU.out A7_1.LNorm.UU_MU.out A7_2.LNorm.UU_MU.out

#Outputs : FInal normlaized numbers containing files : A4_1.LNorm.UU_MU.out A4_2.LNorm.UU_MU.out A7_1.LNorm.UU_MU.out A7_2.LNorm.UU_MU.out
