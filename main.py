try:
    num = int(input("لطفاً یک عدد وارد کن: "))
    
    if num % 2 == 0:
        print(f"{num} → زوج است")
    else:
        print(f"{num} → فرد است")
        
except ValueError:
    print("اشتباه! فقط عدد صحیح وارد کن.")