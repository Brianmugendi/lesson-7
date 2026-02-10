print("marks obtained in 5 subjects")
markOne =int(input())
markTwo =int(input())
markThree =int(input())
markFour =int(input())
markFive =int(input())
tot  =markOne+markTwo+markThree+markFour+markFive
avg =tot/5

if avg>=91 and avg<=100:
    print('your grade a1 ')
elif avg>=81 and avg<91:
    print("your grade is a2")
elif avg>=71 and avg<81:
    print("your grade is b1")
elif avg>=61 and avg<71:
    print("your grade is b2") 
elif avg>=33 and avg<61:
    print("your grade is c1")
else: 
    print("invalid input")