def count_words(text):
    words = text.split()
    return len(words)

if __name__ == "__main__":
    input_string = input("Enter a string: ")
    word_count = count_words(input_string)
    print(f"Number of words: {word_count}")
