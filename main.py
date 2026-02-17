import sys
from stats import get_word_count, get_character_counts, get_character_stats

def get_book_text(filepath):
    with open(filepath, encoding='utf-8-sig') as f:
        return f.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    book_text = get_book_text(book_path)
    
    word_count = get_word_count(book_text)
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")

    char_stats = get_character_stats(get_character_counts(book_text))
    print("--------- Character Count -------")
    for char in char_stats:
        if char["char"].isalpha():
            print(f"{char["char"]}: {char["num"]}")
    print("============= END ===============")

main()