#BMI CALCULATOR

while True:
    
    weight = float(input("Enter your weight : "))
    height = float(input("Enter your height : "))
    bmi=weight/(height)**2
    if bmi ==18.5:
        print("Category: healthyweight")
    elif bmi>18.5 and  bmi <24.5 :
        print("Category: Normal weight")
    elif bmi>24.5 and bmi<29.5:
        print("Category: Overweight")
    else:
        print("Category: Obesity")
