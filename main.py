from stats import get_num_words,get_char_count,sorted_word_list
import sys 

def get_book_text(filePath):
    file_contents = ""
    with open(filePath, encoding="utf-8-sig" ) as f:
        file_contents = f.read()
    
    return file_contents


def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_content = get_book_text(book_path)
    num_words = get_num_words(book_content)
    char_count = get_char_count(book_content)
    sorted_char_list = sorted_word_list(char_count)


    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("---------- Character Count -------")

    for charCount in sorted_char_list:
        if charCount[0].isalpha():
            print(f"{charCount[0]}: {charCount[1]}")

    print("============= END ===============")
    
    
    
main()

