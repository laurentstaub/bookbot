from stats import count_words, count_letters, turn_dict_to_named_dict
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_text = get_book_text(sys.argv[1])
    letters_count = turn_dict_to_named_dict(count_letters(book_text))

    print('''
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------''')
    print(f"Found {count_words(book_text)} total words")
    print("--------- Character Count -------")

    for letter in letters_count:
        if letter["char"].isalpha():
            print(f"{letter['char']}: {letter['num']}")

    print("============= END ===============")

main()
