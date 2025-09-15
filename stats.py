def count_words(text):
    words = text.split()
    return len(words)

def count_letters(text):
    text = text.lower()
    results = {}

    for letter in text:
        if letter not in results:
            results[letter] = 1
        else:
            results[letter] += 1

    return results

def sort_dict(items):
    return items["num"]

def turn_dict_to_named_dict(dict):
    named_list = []

    for key, value in dict.items():
        new_dict = {"char": key, "num": value}
        named_list.append(new_dict)

    named_list.sort(key=sort_dict, reverse=True)
    return named_list
