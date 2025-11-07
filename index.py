import re

text = "My e-mail is text@example.com and my phone number is 123-456-7890"

#mathc a pattern

pattern = r"\w+@\w+\.\w+" #e-mail pattern
match = re.search(pattern, text)
if match:
    print("Email found", match.group()) 

#findall ,matches

pattern = r"\d{3}-\d{3}-\d{4}" #phone number pattern
matches = re.findall(pattern, text)
print("Phone number found", matches)

#replace
pattern = r"\d{3}-\d{3}-\d{4}"
new_text = re.sub(pattern, "XXX-XXX-XXXX", text)
print("redacted text", new_text)
#Basic pattern
r"\d"      # any digit
r"\D"      # any non-digit
r"\w"      # any word character (a-z, A-Z, 0-9, _)
r"\W"      # any non-word character
r"\s"      # any whitespace
r"\S"      # any non-whitespace
r"."       # any character except newline

#Quatifier
r"a+"      # one or more 'a's
r"a*"      # zero or more 'a's
r"a?"      # zero or one 'a'
r"\d{3}"   # exactly 3 digits
r"\d{2,4}" # between 2 and 4 digits

#Groups and all

pattern = r"cat|dog"
match = re.findall(pattern, "I have a cat and dog")
print(match)
