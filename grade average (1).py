#Sol Pueguero
#Grade Analyzer

print('Hello! Lets calculate your test score average. You can decide to drop the lowest grade if you would like')

#Inputs

iNAME= (input('Your name?: '))
iGRADE1= int(input('1st Grade: '))
iGRADE2= int(input('2nd Grade: '))
iGRADE3= int(input('3rd Grade: '))
iGRADE4= int(input('4th Grade: '))
iCHOICE= (input('Drop the last grade? Y or N: '))

#Conversions
 
nFOUR_SCORE= (iGRADE1+iGRADE2+iGRADE3+iGRADE4)/4
nDROPPED_SCORE= (iGRADE1+iGRADE2+iGRADE3)/3


#Statements
lowest = iGRADE1
if iCHOICE== 'Y' or iCHOICE== 'y':
    if iGRADE2< lowest:
        lowest = iGRADE2
        print (f'The average of 3 grades is: {nDROPPED_SCORE}')
lowest = iGRADE2
if iCHOICE== 'Y' or iCHOICE== 'y':
    if iGRADE3< lowest:
        lowest = iGRADE3
        print (f'The average of 3 grades is: {nDROPPED_SCORE}')
lowest = iGRADE3
if iCHOICE== 'Y' or iCHOICE== 'y':
    if iGRADE3< lowest:
        lowest = iGRADE3
        print (f'The average of 3 grades is: {nDROPPED_SCORE}')
lowest = iGRADE4
if iCHOICE== 'Y' or iCHOICE== 'y':
    if iGRADE4< lowest:
        lowest = iGRADE4
        print (f'The average of 3 grades is: {nDROPPED_SCORE}')
elif nDROPPED_SCORE >= 97.0:
    print (f'You got an A+!')
elif nDROPPED_SCORE >= 96.9 or 94.0:
    print (f'You got an A!')
elif nDROPPED_SCORE >= 93.9 or 90.0:
    print (f'You got an A-!')
elif nDROPPED_SCORE >= 89.9 or 87.0:
    print (f'You got an B+!')
elif nDROPPED_SCORE >= 86.9 or 84.0:
    print (f'You got an B!')
elif nDROPPED_SCORE >= 83.9 or 80.0:
    print (f'You got an B-!')
elif nDROPPED_SCORE >= 79.9 or 77.0:
    print (f'You got an C+!')
elif nDROPPED_SCORE >= 76.9 or 74.0:
    print (f'You got an C!')
elif nDROPPED_SCORE >= 73.9 or 70.0:
    print (f'You got an C-!')
elif nDROPPED_SCORE >= 69.9 or 67.0:
    print (f'You got an D+!')
elif nDROPPED_SCORE >= 66.9 or 64.0:
    print (f'You got an D!')
elif nDROPPED_SCORE >= 63.9 or 60.0:
    print (f'You got an D-!')
elif nDROPPED_SCORE >= 59.9:
    print ('You got an F ): ')
elif iCHOICE== 'N' or iCHOICE== 'n':
   print (f'The average of 4 grades is: {nFOUR_SCORE}')
else:
    print('!Has to be Y for Yes or N for No!')












    
