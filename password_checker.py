password = input("enter your password: ")
length = len(password)
has_upper = False
has_lower = False
has_digit = False
has_symbol = False
for ch in password:
 if ch.isupper():
  has_upper = True
 elif ch.islower():
  has_lower = True
 elif ch.isdigit():
    has_digit = True 
 else:
   has_symbol = True 
   score = has_upper + has_lower + has_digit + has_symbol
   if length < 8 or score <=2:
     print("password strength: weak")
   elif score == 3:
     print("password strength: medium")
   else:
     print("password strength: strong")
     


