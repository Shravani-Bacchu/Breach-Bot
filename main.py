breachYear = 2019

# Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

try:
  todaysYear = input("What year is it?\n")
  timePassed = int(todaysYear) - breachYear
  print("That means it has been " + str(timePassed) + " years since the Facebook data breach.")
except ValueError:
  print("Please enter a valid year.")

# Introduces breach
print("Would you like to learn about the Facebook Data Breach?")
giveInfo = input("Type 'yes' or 'no'\n")

# Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options:")
  print("(a) breach details")
  print("(b) organization's response")
  print("(c) I would like to hear your reflection")
  print("(d) How to protect your own information")
  print("(e) Leave the conversation early")
  topic = input()

  if topic.lower() == "a":
    print("In 2019, hackers scraped data from over 530 million Facebook users by exploiting a vulnerability in the platform's contact importer tool. The exposed data included personal details such as phone numbers and email addresses, which were later leaked online.")

  elif topic.lower() == "b":
    print("Facebook patched the exploited vulnerability and downplayed the severity of the breach, stating the data was old and previously scraped. The company did not notify individual users but suggested general account security practices.")

  elif topic.lower() == "c":
    break

  elif topic.lower() == "d":
    print("To protect your information, make sure to store your passwords securely and don't reuse the same password for multiple websites. Use two-factor authentication where possible.")

  elif topic.lower() == "e":
    print("Ending the conversation early. Thanks for chatting!")
    exit()

  else:
    print("Choose one of the options listed.")

  input("Press enter to continue\n")

# Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

# Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options:")
  print("(a) relation to CIA Triad")
  print("(b) my reaction")
  print("(c) my advice")
  print("(d) none")
  print("(e) Leave the conversation early")
  topic = input()

  if topic.lower() == "a":
    print("The 2019 Facebook data breach primarily violated the Confidentiality aspect of the CIA Triad, as personal user data was exposed without authorization. It also raised concerns about Integrity, since leaked data could be used maliciously or altered to mislead others.")

  elif topic.lower() == "b":
    print("I disagree with the organization's response because I think Facebook should have let users know that data was stolen right away, so users can be on alert.")

  elif topic.lower() == "c":
    print("I would convince victims to take action by saying personal information can be used to steal their identity. My advice would be to change any accounts that used the same password.")
  
  elif topic.lower() == "d":
    break
  elif topic.lower() == "e":
    print("Thanks for chatting with me, and I hope you learned something new!")
    exit()

  else:
    print("Choose one of the options listed.")

  input("Press enter to continue\n")
# Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")
