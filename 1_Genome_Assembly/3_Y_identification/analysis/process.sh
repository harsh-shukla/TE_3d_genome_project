awk 'NR<2{print $0;next}{print $0| "sort"}' ../female/female.coverage > combined.1.cov
awk 'NR<2{print $0;next}{print $0| "sort"}' ../male/male.coverage | cut -f4,5,6,7,8,9 | paste combined.1.cov - > combined.cov

rm combined.1.cov

python process.py combined.cov combined.r.cov


#awk -F"\t" 'NR>1 {if($16>2 && $10>=5) print $0}' combined.r.cov | column -t  | wc -l

awk -F"\t" 'NR>1 {if($16>2 && $10>=5) print $1}' combined.r.cov  > Y_linked.tmp
awk -F"\t" 'NR>1 {if($16==-1 && $10>=5) print $1}' combined.r.cov  >> Y_linked.tmp

awk -F"\t" 'NR>1 {if($16==-1 && $12>0) print $1}' combined.r.q0.cov >> Y_linked.tmp

sort Y_linked.tmp | uniq > Y_linked.lst

rm Y_linked.tmp
