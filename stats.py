def get_word_count(text):
    return len(text.split())

def get_character_counts(text):
    chars = {}
    for char in text:
        char = char.lower()
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1

    return chars

def sort_by_num(characters):
    return characters["num"]

def get_character_stats(characters):
    character_stats = []
    for char in characters:
        char_stats = {}
        char_stats["char"] = char
        char_stats["num"] = characters[char]
        character_stats.append(char_stats)
    character_stats.sort(reverse=True, key=sort_by_num)
    return character_stats