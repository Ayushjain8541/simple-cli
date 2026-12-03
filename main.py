from stats import get_num_words, count_characters, chars_dict_to_sorted_list
import sys

def main():
    if len(sys.argv) < 2:
        print("Please use the program correctly: Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    books_count = get_num_words(file_path)
    sorted_characters = chars_dict_to_sorted_list(count_characters(file_path))

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {books_count} total words")
    print("--------- Character Count ---------")
    for char, count in sorted_characters:
        print(f"{char}: {count}")
    print("============= END ===============")
main()