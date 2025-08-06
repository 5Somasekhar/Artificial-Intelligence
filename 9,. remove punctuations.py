import string

text = input("Enter a string with punctuations: ")
translator = str.maketrans('', '', string.punctuation)
clean_text = text.translate(translator)
print("String without punctuations:")
print(clean_text)
