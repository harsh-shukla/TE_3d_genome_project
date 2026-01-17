

python3 combine_Recs_bed.2.py A4.Hifi.Scaf.Repeat.MT.fasta.out  A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.out # combine records greater within 200 bp

python3 get_TE_final_list.5kbCOMB.py A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.out A4.Hifi.Scaf.Repeat.MT.fasta.COMBINED.EU.5kCOMB.out #filter TEs records less than 1000 bp and also combine TEs within 5kb of each other 
