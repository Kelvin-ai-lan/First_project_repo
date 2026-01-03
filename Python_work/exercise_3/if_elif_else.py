print("What is your rank in pupg:\n")
bronze = 100
silver = 500
gold   = 1000
platinum = 10000
diamond = 100000
ace = 1000000
conqueror = 1000000000
level = [bronze, silver, gold, platinum, diamond, ace, conqueror]#type: ignore
if level[0] == 100: #type: ignore
 print("you are a Bronze player")
if level[1] == 500:
 print("you are a Silver player")
if level[2] == 1000:
 print("you are a Gold player")
if level[3] == 10000:
 print("you are a Platinum player")
if level[4] == 100000:
 print("you are a Diamond player")
if level[5] == 1000000:
 print("you are an Ace player!")
if level[6] == 1000000000:
 print("Congrats!, you are a Conqueror player!!")
age = 12
if age > 17:
 print("Your admission cost is $0.")
elif age > 18:
 print("Your admission cost is $25.")
else:
 print("Your admission cost is $40.")


