# 🚨 Don't change the code below 👇
print("Welcome to the Love Calculator!")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")
# 🚨 Don't change the code above 👆

#Write your code below this line 👇
name1_lower = name1.lower()
name2_lower = name2.lower()

true_count = 0
true_count += name1_lower.count('t')
true_count += name1_lower.count('r')
true_count += name1_lower.count('u')
true_count += name1_lower.count('e')

true_count += name2_lower.count('t')
true_count += name2_lower.count('r')
true_count += name2_lower.count('u')
true_count += name2_lower.count('e')

love_count = 0
love_count += name1_lower.count('l')
love_count += name1_lower.count('o')
love_count += name1_lower.count('v')
love_count += name1_lower.count('e')

love_count += name2_lower.count('l')
love_count += name2_lower.count('o')
love_count += name2_lower.count('v')
love_count += name2_lower.count('e')

final_value = int(str(true_count) + str(love_count))

if (final_value < 10 or final_value > 90):
  print(f"Your score is {final_value}, you go tofether like coke and mentos.")
elif (final_value >= 40 and final_value <= 50):
  print(f"Your score is {final_value}, you are alright together.")
else:
  print(f"Your score is {final_value}")