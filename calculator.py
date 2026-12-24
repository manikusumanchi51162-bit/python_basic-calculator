while True:
    n1=float(input("enter n1="))
    n2=float(input("enter n2="))
    print("enter choice /,*,-,+")
    ch=input("enter choice=")
    match ch:
        case "+":
           print("addition")
           print(f"{n1}+{n2}={n1+n2}")
        case "-":
            if n1==n2:
                print("zero")
            else:
                print("subraction")
                print(f"{n1}-{n2}={n1-n2}")
        case "*":
            if n1==0 or n2==0:
                print("zero")
            else:
                print("multiplication")
                print(f"{n1}*{n2}={n1*n2}")
        case "/":
            if n2==0:
                print("infinite")
            else:
                print("division")
                print(f"{n1}/{n2}={n1/n2:.2f}")
        case _:
            print("invalid")
            break
