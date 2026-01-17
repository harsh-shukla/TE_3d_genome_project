awk 'NR<2{print $0;next}{print $0| "sort"}' ../female/female.q0.coverage > combined.1.q0.cov
awk 'NR<2{print $0;next}{print $0| "sort"}' ../male/male.q0.coverage | cut -f4,5,6,7,8,9 | paste combined.1.q0.cov - > combined.q0.cov

rm combined.1.q0.cov

python process.py combined.q0.cov combined.r.q0.cov



