import random

otp = random.randint(100000, 999999)
print("your otp is:", otp)

entered_otp = int(input("enter the otp:"))

if entered_otp == otp:
    print("✔ OTP verifief sucesfully!")
else:
    print("❌ Invaild OTP. please try again.")