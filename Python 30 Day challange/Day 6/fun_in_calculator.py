print("1 for addition")
print("2 for substraction")
print("3 for multiply")
print("4 for devide")
print("5 for mode")
number = int(input("Enter Your Choice For Calculate:"))

match number:
    case 1:
        n = int(input("enter the first number : "))
        m = int(input("enter the second number : "))
        
        def sum(a,b):
         return a+b
        add = sum(m,n)
        print(add)
   
    case 2:
        n = int(input("enter the first number : "))
        m = int(input("enter the second number : "))
        def min(a,b):
         return a-b
        minus = min(m,n)
        print(minus)
    
    case 3:
        n = int(input("enter the first number : "))
        m = int(input("enter the second number : "))
        def mul(a,b):
          return a*b
        multi =mul(m,n)
        print(multi)
   
    case 4:
        n = int(input("enter the first number : "))
        m = int(input("enter the second number : "))
        def dev(a,b):
          return a/b
        deve = dev(m,n)
        print(deve)

    case 5:
        n = int(input("enter the first number : "))
        m = int(input("enter the second number : "))
        def mod(a,b):
          return a%b
        mode = mod(m,n)
        print(mode)








