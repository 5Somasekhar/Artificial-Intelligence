def sort_sentence_alphabetically(sentence):

    import string
    translator = str.maketrans('', '', string.punctuation)
    cleaned_sentence = sentence.translate(translator)

    words = cleaned_sentence.split()

    sorted_words = sorted(words, key=str.lower)

    sorted_sentence = ' '.join(sorted_words)
    return sorted_sentence


sentence = input("Enter a sentence: ")
sorted_sentence = sort_sentence_alphabetically(sentence)
print("Sorted sentence (alphabetical order):")
print(sorted_sentence)
