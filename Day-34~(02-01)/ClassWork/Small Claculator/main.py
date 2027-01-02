#Import Required Modules
#Import Module Syntax: import module_name

#importing Module
import adddition

#import function from module
from subtraction import sub

import multiplication

from division import div

#main block
if __name__ == '__main__':
    #main code
    print('Welcome to Small Calculator')

    while True:

        print('''Select Operation: 
                                    1.Addition
                                    2.Subraction
                                    3.Multiplication
                                    4.Division
                                    5.Exit
            ''')
        
        choice = int(input('Enter Your Operation: '))
        
        if choice == 1:
            a,b = map(int, input('Enter Two Numbers with Space: ').split())
            res = adddition.add(a=a, b=b)
            print(res)

        elif choice == 2:
            a,b = map(int, input('Enter Two Numbers with Space: ').split())
            res = sub(a=a, b=b)
            print(res)

        elif choice == 3:
            a,b = map(int, input('Enter Two Numbers with Space: ').split())
            res = multiplication.mul(a=a, b=b)
            print(res)

        elif choice == 4:
            a,b = map(int, input('Enter Two Numbers with Space: ').split())
            res = div(a=a, b=b)
            print(res)

        elif choice == 5:
            print('Bye Bye Buddy')
            break
        
        else:
            print("Invalid Choice, Select in between 1-5")