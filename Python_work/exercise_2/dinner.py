dinner_list = ["john connor", "Lionel Messi", "Davido"]
print("\n\t\t\t\tINVITE MESSAGES\n")
message1 = f'Guest List 1: It would be my honor if {dinner_list[0].title()} had a dinner with me, so please {dinner_list[0].title()} come visit me on my dinner'
message2 = f'Guest List 2: I would love {dinner_list[1].title()} to come visit me on my dinner'
message3 = f'Guest List 3: The baddest {dinner_list[2].title()}, i would love to have you come to my dinner brother'
print(message1)
print(message2)
print(message3)
sad_message = f"\nIt is so sad that {dinner_list[2].title()} can't make it for my dinner\n"
print(sad_message)
#deleting the second elements in the list.
del dinner_list[2]
#adding a new element in my list to replace the second element
dinner_list.append("Haaland")
#Creating a new message
print("\t\t\t\tNEW INVITE MESSAGES\n")
new_message = f'Guest List 1: It would be my honor if {dinner_list[0].title()} had a dinner with me, so please {dinner_list[0].title()} come visit me on my dinner'
new_message1= f'Guest List 2: I would love {dinner_list[1].title()} to come visit me on my dinner'
new_message2 =f"Guest List 3: Hey {dinner_list[2].title()}, i am big fan of you bro, i would love it if you come to my dinner"
print(new_message)
print(new_message1)
print(new_message2)

print("\n\t\t\t\tA BIGGER DINNER TABLE FOR MY GUEST\n")
#adding a new element in my list
dinner_list.append("juice wrld")
#Using the numbers starting from zero, i used the insert string to add elements through the numbers you typed.
dinner_list.insert(0,'john cena')
dinner_list.insert(2, 'Elon Musk')
new_message = f'Guest List 1: It would be my honor if {dinner_list[0].title()} had a dinner with me, so please {dinner_list[0].title()} come visit me on my dinner'
new_message1 = f'Guest List 2: I would love {dinner_list[1].title()} to come visit me on my dinner'
new_message2 = f"Guest List 3: Hey {dinner_list[2].title()}, i am big fan of you bro, i would love it if you come to my dinner"
new_messages3 = f'Guest List 4: Hello {dinner_list[3].title()}, i would love you to come to my dinner'
new_messages4 = f'Guest List 5: Hello {dinner_list[4].title()}, i would love you to come to my dinner'
new_messages5 = f'Guest List 6: Hello {dinner_list[5].title()}, i would love you to come to my dinner'
print(new_message)
print(new_message1)
print(new_message2)
print(new_messages3)
print(new_messages4)
print(new_messages5)

print("\n\t\t\t\tI AM SORRY TO SAY THIS BUT MY TABLE I ORDERED HAS NOT COME SO I AM GOING TO INVITE ONLY TWO GUESTS\n")
#using pop to remove the elements from the list
Remove_Guest_list = dinner_list.pop(5) 
new_message_0 =f"\nI am really sorry {Remove_Guest_list.title()}, i can't invite you for dinner\n"
print(new_message_0)
Remove_Guest_list1 = dinner_list.pop(1)
new_message_1 =f"\nI am really sorry {Remove_Guest_list1.title()}, i can't invite you for dinner\n"
print(new_message_1)
Remove_Guest_list3 = dinner_list.pop(3)
new_message_3 =f"\nI am really sorry {Remove_Guest_list3.title()}, i can't invite you for dinner\n"
print(new_message_3)
Remove_Guest_list4 = dinner_list.pop(0)
new_messages_4 =f"\nI am really sorry {Remove_Guest_list4.title()}, i can't invite you for dinner\n"
print(new_messages_4)
new_messages_5 = f'\n{dinner_list[0].title()}, you are still invited to my dinner\n'
new_message_6 = f'\n{dinner_list[1].title()}, you are still invited to my dinner\n'
print(new_messages_5)
print(new_message_6)
#deleting the last two elements
del dinner_list[0]
del dinner_list[0]
print(dinner_list)
#Using len function to count the number of elements in the list
Number_of_Guest = len(dinner_list)
new_message_7 = f'\nThe number of guest is {Number_of_Guest}'
print(new_message_7)

