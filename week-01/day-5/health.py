name = input("enter your name: ").strip()
weight = float(input("enter your weight (kg): "))
height_cm = float(input("enter your height (cm): "))
height_m = height_cm / 100
bmi = weight /(height_m ** 2)
water = weight * 0.033
bmi_formatted = f"{bmi:.1f}"
water_formatted = f"{water:.2f}"
print(f"hi, {name}")
print(f"your BMI is {bmi_formatted} and daily water intake is {water_formatted} liters.")