def show_result(name,value):
    if value:
        print(name,": Yes")
    else:
        print(name,": No")  

password = input("Enter your password:")
length = len(password)
print("\n========== PASSWORD ANALYSIS ==========")
print("Password Length:",length)

has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_symbol = any(not char.isalnum() for char in password)



show_result("Uppercase",has_upper)
show_result("Lowercase",has_lower)
show_result("Digit",has_digit)
show_result("Special Character",has_symbol)

score=0 

if length>=8:
    score+=1

if  has_upper:
     score+=1

if has_lower:
    score+=1 

if has_digit: 
     score+=1 

if has_symbol:
    score+=1

print("Score : ",score,"/5")
  
if length<8:
    print("Password Strength : weak Password")

else:
    if score==5:
        print("Password Strength : Strong Password")
    
    elif score==3 or score==4 :
         print("Password Strength : Medium Password")
    
    else:
        print("Password Strength : Weak Password")

