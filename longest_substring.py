def longest_substring_without_repeats(text):
    start_index = 0
    used_letters = set()
    max_length = 0

    for current_index in range(len(text)):
        while text[current_index] in used_letters:
            used_letters.remove(text[start_index])
            start_index += 1

        used_letters.add(text[current_index])

        current_length = current_index - start_index + 1
        max_length = max(max_length, current_length)

    return max_length


print(longest_substring_without_repeats("abcabcbb"))
print(longest_substring_without_repeats("bbbbb")) 
