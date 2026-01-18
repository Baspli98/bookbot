from stats import get_number_of_words, get_character_dict, get_book_report
import sys

def main():

    if (len(sys.argv)) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    BOOK_PATH = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {BOOK_PATH}...")
    print("----------- Word Count ----------")
    num_words = get_number_of_words(BOOK_PATH)
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    character_dict = get_character_dict(BOOK_PATH)
    report = get_book_report(character_dict)
    for line in report:
        if line['char'].isalpha():
            print(f"{line['char']}: {line['num']}")
    print("============= END ===============")
    sys.exit(0)

main()