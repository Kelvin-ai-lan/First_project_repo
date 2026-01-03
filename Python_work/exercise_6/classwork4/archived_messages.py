def show_message(messag):
    for message in messag:
        print(message)
text_messages = ['how are you', 'i am fine', 'i love python', 'hello world']
show_message(text_messages)

def send_message(messages, sent_messages):
   while messages:
       current_messages = messages.pop()
       print(current_messages)
       sent_messages.append(current_messages)
text_messages = ['how are you', 'i am fine', 'i love python', 'hello world']
sent_messages = []
send_message(text_messages[:], sent_messages)
print('original list:', text_messages)
print('sent messages', sent_messages)
print(text_messages)


