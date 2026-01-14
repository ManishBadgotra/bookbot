characters_dict = {}

def words_counter(text) -> int:
    total_words = text.split()
    return len(total_words)

def count_characters(word) -> None:
    splited_word = word.split()

    for character in splited_word:
        # char = {}
        character = character.lower()
        count = characters_dict.get(character)
        if count == None:
            characters_dict[character] = 1
        else:
            characters_dict[character] = count + 1
        # char["char"] = character
        # char["num"] = characters_dict.get(character)
        
        # formatted_charaters_list.append(char)

    



def sorted_dict(dict) -> list:
    formatted_charaters_list =[]
    for k in dict:
        temp_dict = {}
        temp_dict["char"] = k
        temp_dict["num"] = dict.get(k)
        formatted_charaters_list.append(temp_dict)
    return formatted_charaters_list