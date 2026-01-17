import os
import re
import sys
import subprocess

#pairfile = gzip.open(sys.argv[1],'rt')  # Open the gzip file in read (text ) mode
pairfile = open(sys.argv[1],'r')         # Open the file in read  mode

fout = open(sys.argv[2],'w')

#### Define EU(or Het) boundaries
boundries={}
boundries['2L']=[125192,22589398]
boundries['2R']=[5655931,24632545]
boundries['3L']=[179653,22918508]
boundries['3R']=[6130578,33968707]
boundries['X']=[180153,23366779]

for line in pairfile:

    if line[0:2]=="##" or line[0:1]=="#" or line=="\n":   # Ignore the headers
        fout.write(line) 
        continue
        
    cols = re.split("\t|\n",line)
    
    if cols[7]=="MU" and (cols[3] in ['2L','2R','3L','3R','X']):                       # Process only MU pairs in 2L,2R,3L,3R,X

        curr_chr = cols[3]
        curr_pos = int(cols[4])
        
        if (curr_pos>=boundries[curr_chr][0] and curr_pos<=boundries[curr_chr][1]):   ## Process only positions where the unique hit is in EU 

            seq  = (cols[10])
            qual = ''.join([char*len(seq) for char in 'I']) + '")'     
            arg1 = '<(echo -e "@R1\\n' + seq + '\\n+\\n' + qual 
            
            # Run bwa mem in memory
            #output = subprocess.Popen(['bwa','mem','-a','../../final_reference/A4.Hifi.Scaf.MT.fasta',arg1])
            result = subprocess.run(['bwa','mem','-aq','/dfs7/grylee/hgshukla/HiC_Project/A4/referenceRepAdded/A4.Hifi.Scaf.Repeat.MT.fasta',arg1],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL).stdout.decode('utf-8')
            
   
            col1 = re.split('\n',result)
            first_record=True
            hetrochromatic=True
   
            for i in range(0,len(col1)-1):         # The processing of sam records starts here     
                if col1[i][0]!="@":

                    col2 = re.split('\t',col1[i])
                    
                    
                    if int(col2[4])>0:                 # If part  of sequence has a unique alignment ignore that record (that should be generally closer to unique part of that record for single ligation type)
                        continue                    
                    
                    else:                               # if that particular alignment has mapq 0 (multi mapping)
                          
                        if first_record:                # if it is the first record process NM and AS                         

                            sam_chr = col2[2]   
                            sam_pos = int(col2[3])
                                
                            if sam_chr in ['2L','3L','X']:
                                is_het = (sam_pos >= boundries[sam_chr][1]) 
                            elif sam_chr=="4" or sam_chr[0]=="Y" or sam_chr[0:3]=="ptg":
                                is_het = True
                            elif sam_chr in ['2R','3R']:                                
                                is_het = (sam_pos <= boundries[sam_chr][0])
                            else:                                                      # chr is mitochondria 
                                is_het = False

                            if not(is_het):
                                hetrochromatic=False
                                break

                            col3 = re.split(':',col2[11])
                            NM = int(col3[2])
                                               
                            if (NM > 3 and sam_chr[0:4]!="ptg_") or (NM > 15 and sam_chr[0:4]=="ptg_"):
                                hetrochromatic=False
                                break                                    
                                                                
                            col4 = re.split(':',col2[13])
                            AS  = int(col4[2])
                    
                            first_record=False
                            
                            
                        else:                          # if the record is second record and onwards
                            col4 = re.split(':',col2[13])
                            curr_AS  = int(col4[2])                           
 
                            if curr_AS < AS:           # Dont process hits that has alignment score less than the best one(first non unique record)
                                break
                                
                            sam_chr = col2[2]   
                            sam_pos = int(col2[3])
                                
                            if sam_chr in ['2L','3L','X']:
                                is_het = (sam_pos >= boundries[sam_chr][1]) 
                            elif sam_chr=="4" or sam_chr[0]=="Y" or sam_chr[0:3]=="ptg":
                                is_het = True
                            elif sam_chr in ['2R','3R']:                                
                                is_het = (sam_pos <= boundries[sam_chr][0])
                            else:                                                      # chr is mitochondria 
                                is_het = False


                            if not(is_het):
                                hetrochromatic=False
                                break
                                
            if hetrochromatic:
                str_print = cols[0] + "\t" + "Het" + "\t" + cols[2] + "\t" + cols[3] + "\t" + cols[4] + "\t" + cols[5] + "\t" + cols[6] + "\t" + cols[7] + "\t" + cols[8] + "\t" + cols[9]  + "\t" + cols[10] + "\t" + cols[11] + "\n"
                #print(str_print)
                fout.write(str_print)
            else:
                fout.write(line)                      


            #break
            
        else:     ## The unique hit is in hetrochromatin
            fout.write(line)           # Write the pair as it is
            
    else:   ## write the UU pair as it is or The unique hit is in on Y or 4 or extra(ptg.._) contigs
    
        fout.write(line)
        
        
        
fout.close()
pairfile.close()
