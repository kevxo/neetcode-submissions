from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    chars = list(word)
    chars_dict = {}

    for c in chars:
        if c in chars_dict:
            chars_dict[c] += 1
        else:
            chars_dict[c] = 1

    return chars_dict




# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
