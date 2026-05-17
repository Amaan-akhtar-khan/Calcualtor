import math


def show_history():
    ask = get_ope('''What would you like do:
                  1.Show History
                  2.Clear History''',1,3)
    if ask == 1:
        file = open('daa.txt' ,'r' )
        data = file.read()
        if data != '':
           print('History ---->')
           print(data)
        else:
            print('No History to show')
        file.close()
    elif ask == 2:
        cnf = get_ope('Confirm Delete History:\n 1. YES \n 2.NO \n ----->' , 1 , 3)
        if cnf == 1:
          file = open('daa.txt' , 'w')
          file.close()
        else :
            return

    

def add_and_print(x):
    file = open('daa.txt' , 'a')
    file.write(f'{x}\n')
    print(x)
    file.close()

def add(x,y):
    z = x + y
    add_and_print(f'{x} + {y} = {z}')

def sub(x,y):
    z = x - y 
    add_and_print(f'{x} - {y} = {z}')

def mul(x,y):
    z = x * y
    add_and_print(f'{x} x {y} = {z}')

def div(x,y):
    z = x / y
    add_and_print(f'{x} / {y} = {z}')

def power(x,y):
    z = x ** y
    add_and_print(f'{x} to the power {y} is {z}')

def percent(x , y):
    z = x / y * 100
    add_and_print(f'{x} is {z}% of {y}')

def square_root(x):
    z = math.sqrt(x)
    add_and_print(f'The root of {x} is {z}')

def get_ope(y,a,b):
    while True:
        try:
            x = int(input(y))
            if x not in range(a,b):
                print('Invalid operation.')
                continue
            return x
        except ValueError:
            print('Enter a valid number.')

def get_num(y):
    while True:
        try:
            x = float(input(y))
            return x 
        except ValueError:
            print('Enter a valid number.')



def main():
    print('''             ========================
                   PYTHON CALC
             ========================
              1. Addition
              2. Subtraction
              3. Multiplication
              4. Division
              5. Power
              6. Square Root
              7. Percentage
              8. History Settings 
              9. Exit
             ========================  ''')
    ope = get_ope('Enter the operation you would like to perform:',1,10)
    if ope == 9:
       print('Exiting...')
       return False 

    if ope != 8:
       a = get_num('Enter the first number:')
       while ope == 6 and a < 0:
           print('Cannot root a negative number')
           a = get_num('Enter the first number:')
        
    if ope not in [6,8]:
        b = get_num('Enter the second number:')
        while ope == 4 and b == 0 :
            print('Enter a valid number.')
            b = get_num('Enter the second number:')

    if ope == 1:
        add(a,b)
    elif ope == 2:
        sub(a,b)
    elif ope == 3:
        mul(a,b)
    elif ope == 4:
        div(a,b)
    elif ope == 5:
        power(a,b)
    elif ope == 6:
        square_root(a)
    elif ope == 7:
        percent(a,b)
    elif ope == 8:
        show_history()
    print('------------------------------')
        
while True:
    result = main()
    if result is False:
        break

'''
clear history feature
save history to file
GUI calculator
GitHub upload
README.md
version naming
'''


