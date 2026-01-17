cat header.pairs > A4_S1.FinalComb.pairs  # header

for f in ./*.output                       # Mu records 
do

  #echo "Processing $f file..."
  cat $f >> A4_S1.FinalComb.pairs

done

cat UU.pairs >> A4_S1.FinalComb.pairs    # MU records


# The below code does the filtering
python3 filter_MU_mapq30.py A4_S1.FinalComb.pairs A4_S1.FinalComb.MUmapqF.pairs
