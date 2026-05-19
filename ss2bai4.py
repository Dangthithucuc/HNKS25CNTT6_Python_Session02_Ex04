age = int(input("Nhập tuổi"))
systolic_blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))
if systolic_blood_pressure > 90 and systolic_blood_pressure < 140:
    if blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
else:
    print("TỪ CHỐI PHẪU THUẬT")
    
