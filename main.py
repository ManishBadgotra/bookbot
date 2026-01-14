import sys
from stats import words_counter, count_characters, characters_dict, sorted_dict

def get_book_text(filepath) -> str:
    with open(filepath) as file:
        files_content = file.read()
        # print(files_content)
        return files_content

def sort_on(items) -> int:
    return items["num"]



if __name__ == "__main__":



    args = sys.argv

    if len(args) > 1:
        books_text = get_book_text(args[1])
        total_words_in_numbers = words_counter(books_text)
        # print(f"Found {total_words_in_numbers} total words")

        for word in books_text:
            count_characters(word)
        

        # print(characters_dict)

        print("============ BOOKBOT ============")
        print("Analyzing book found at books/frankenstein.txt...")
        print("----------- Word Count ----------")
        print(f"Found {total_words_in_numbers} total words")
        print("--------- Character Count -------")

        characters_dict_list = sorted_dict(characters_dict)

        characters_dict_list.sort(reverse=True, key=sort_on)
        # print(characters_dict_list)

        for d in characters_dict_list:
            counter = 0
            for v in d.values():
                if counter == 1:
                    print(f"{v}")
                    break
                
                if type(v).__name__ == "str":
                    if v.isalpha():
                        print(f"{v}: ", end="")
                        counter = counter + 1


        print("============= END ===============")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)