def get_book_text(path_to_file):
    file_contents = ""
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def get_number_of_words(path_to_file):
    num_words = len(get_book_text(path_to_file).split())
    return num_words

def get_character_dict(path_to_file):
    characters = {}
    for character in (get_book_text(path_to_file).lower()):
        if character in characters:
            characters[character] += 1
        else:
            characters[character] = 1
    return characters

def sort_on(items):
    return items['num']

def get_book_report(characters_dict):
    report = list()
    for character in characters_dict:
        line_dict = {}
        line_dict['char'] = character
        line_dict['num']  = characters_dict[character]
        report.append(line_dict)
        
    report.sort(reverse=True, key=sort_on)
    return report