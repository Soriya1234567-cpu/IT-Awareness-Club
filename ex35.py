# Join a list of three words into one string.

def join_words(words):
    joined_string = ""
    for word in words:
        joined_string += word
    return joined_string

print(join_words(["Hello", "World", "!"]))