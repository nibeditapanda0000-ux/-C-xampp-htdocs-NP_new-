# name=input("Enter your name")
# print("Good morning,"+ name)

# a=input("Enter your name sweetu :")
# print("I LOVE YOU ,"+ a)
# first question is solved above next----->

letter='''Dear <|NAME|>,
YOU ARE SELECTED!
Have a great day ahead!
Thanks and regards,
Date: <|DATE|>
'''
name= input("Enter your name\n")
date= input("Enter Date\n")
letter=letter.replace("<|NAME|>",name)
letter=letter.replace("<|DATE|>",date)
print(letter)