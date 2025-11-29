def add(a,b):
    return a + b
def sub(a,b):
    return a-b
def multilply(a,b):
    return a * b
def divide(a , b):
    if b == 0 :
        return "division by zero"
    return a/b
def calculator():
    while True:
        print('simple calculator')
        print('1 ADDITION')
        print("2 SUBTRACTION")
        print('3 MULTIPLICATION')
        print('4 DIVISION')
        print("5 EXIT")
    
        choice = input("select from (1-5) :")

        if choice == '5':
          print("exiting calculaton , gooood bye")
          break

        if choice in ['1','2','3','4',]:
            try:
               num1 = float(input("enter first number :"))
               num2 = float(input('enter the seconed number :'))
            except ValueError:
               print("print correct numeric values")
               continue
            if choice=='1':
               result = add(num1 , num2)
            elif choice == '2':
               result = sub(num1 ,num2)   
            elif choice == '3':
               result = multilply(num1 ,num2)
            elif choice == '4':
               result = divide(num1 ,num2)   

            print(f"Result : {result}")   
        else:  
                print(" put correct values to perform calculation")

calculator()                