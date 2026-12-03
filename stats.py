def get_num_words(file_path):
    with open(file_path, "r") as file:
        file_contents = file.read()
        word_count = len(file_contents.split())
        return word_count

def count_characters(file_path):
    with open(file_path, "r") as file:
        file_contents = file.read()
        char_count = {}
        for char in file_contents:
            char = char.lower()
            char_count[char] = char_count.get(char, 0) + 1
        return char_count

def sort_on(char_count: tuple[str, int]) -> int:
    return char_count[1]

def chars_dict_to_sorted_list(chars_dict: dict[str, int]) -> list[tuple[str, int]]:
    sorted_list = []
    for char, count in chars_dict.items():
        if char.isalpha():
            sorted_list.append((char, count))
    sorted_list.sort(key=sort_on, reverse=True)
    return sorted_list
