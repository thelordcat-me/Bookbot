from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def sort_on(output: tuple[str, int]) -> int:
    return output[1]

def get_num_words (bookText: str) -> int:
    words = str.split(bookText)
    return len(words)

def get_char_count(bookText: str) -> {str,int}: 
    char_count={} 
    for char in bookText.lower():    
        if char in char_count:
            char_count[char] = char_count[char] + 1
        else:
            char_count[char] = 1
    return char_count

def sorted_word_list(char_count):
    output = []
    for i in char_count:
       characterCount = (i , char_count[i])
       output.append(characterCount)
    
    
    return sorted(output, reverse=True, key=sort_on)
