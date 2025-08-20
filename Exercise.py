# Python String 113 exercises
# 1. Write a Python program to calculate the length of a string.
def string_length (s):
    return len(s)

# 3. Write a Python program to get a string made of the first 2 and last 2 characters of a given
def first_last_two (s):
    if len(s) < 2:
        return s[:2] + s[-2:]

# 4. Write a Python program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself
def replace_first_char (s):
    if not s:
        return s
    first = s[0]
    return first + s[1:].replace(first, "$")

# 5. Write a Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
def swap_and_combine( a, b):
    if len(a) < 2 or len(b) < 2:
        return a + " " + b
    return b[:2] + a[2:] + " " + a[:2] + b[2:]

# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If it already ends with 'ing', add 'ly' instead. If length < 3, leave unchanged
def add_ing_ly (s):
    if len(s) < 3:
        return s
    if s.endswith("ing"):
        return s + "ly"
    return s + "ing"

# 7. Write a Python program to find the first appearance of the substrings 'not' and 'poor' in a given
def not_poor_replace (s):
    not_index = s.find("not")
    poor_index = s.find("poor")
    if poor_index > not_index > -1:
        return s[:not_index] + "goof" + s[poor_index + 4:]
    return s

# 8. Write a Python function that takes a list of words and return the longest word and the length of the longest one
def longest_word (words):
    if not words:
        return None, 0
    longest = max(words, key=len)
    return longest, len(longest)

# 9. Write a Python program to remove the nth index character from a nonempty string.
def remove_nth_char (s, n):
    if n < 0 or n >= len(s):
        return s
    return s[:n] + s[n+1:]

# 10. Write a Python program to change a given string to a newly string where the first and last chars have been exchanged
def swap_first_last (s):
    if len(s) < 2:
        return s
    return s[-1] +s[1:-1] + s[0]

# 13. Write a Python script that takes input from the user and displays that input back in upper and lower cases.
user_input = input ("Enter a string: ")
print (user_input.upper())
print (user_input.upper())

# 14. Write a Python program that accepts a comma-separated sequence of words as input and prints the distinct words in sorted form (alphanumerically).

# 15. Write a Python function to create an HTML string with tags around the word(s).
def add_tags (tag, words):
    return f"<{tag}>{words}</{tag}>"

# 16. Write a Python function to insert a string in the middle of a string.
def insert_middle (brackets, word):
    mid = len(brackets) // 2
    return brackets[:mid] + word + brackets[mid:]

# 17. Write a Python function to get a string made of 4 copies of the last two characters of a specified string (length must be at least 2).
def four_copies_last_two (s):
    if len(s) < 2:
        return s
    last_two = s[-2:]
    return last_two * 4

# 18. Write a Python function to get a string made of the first three characters of a specified string. If the length of the string is less than 3, return the original string.
def first_three (s):
    if len(s) < 3:
        return s
    return s[:3]

# 19. Write a Python program to get the last part of a string before a specified character.
def before_char (s, char):
    index = s.find(char)
    if index == -1:
        return s[:index]

# 20. Write a Python function to reverse a string if its length is a multiple of 4.
def to_upper_if_two_upper (s):
    upper_count = sum(1 for c in s[:4] if c.isupper())
    if upper_count >= 2:
        return s.upper()
    return s

# 21. Write a Python function to convert a given string to all uppercase if it contains at least 2 uppercase characters in the first 4 characters.
def to_upper_if_two (s):
    upper_count = sum(1 for c in s[:4] if c.isupper())
    if upper_count >= 2:
        return s.upper()
    return s

# 22. Write a Python program to sort a string lexicographically.
def lex_sort(s):
    return "".join(sorted(s))

# 23. Write a Python program to remove a newline in Python.
def remove_newline (s):
    return s.replace("\n", " ")

# 24. Write a Python program to check whether a string starts with specified characters.
def starts_with (s,prefix):
    return s.startswith(prefix)

# 27. Write a Python program to remove existing indentation from all the lines in a given text.
def remove_indentation (text):
    return textwrap.dedent(text)

# 28. Write a Python program to add prefix text to all of the lines in a string.
def add_prefix(text, prefix):
    lines = text.split("\n")
    return "\n".join(prefix + line for line in lines)

# 29. Write a Python program to set the indentation of the first line.
def set_first_line_indent(text, indent):
    lines = text.split("\n")
    if lines:
        lines[0] = " " * indent + lines[0]
    return "\n".join(lines)

# 39. Write a Python program to reverse a string.
def reverse_string (s):
    return s[::-1]

# 40. Write a Python program to reverse words in a string.
def reverse_word(s):
    s = s.split()
    return "".join(reversed(s))

# 41. Write a Python program to strip a set of characters from a string.
def strip_chars(s, chars):
    return s.translate({ord(c): None for c in chars})

# 44. Write a Python program to print the index of a character in a string.
def print_char_indices(s):
    for i, char in enumerate(s):
        print(f"Current character {char} position at {i}")

# 45. Write a Python program to check whether a string contains all letters of the alphabet.
import string

def has_all_alphabet(s):
    return set(string.ascii_lowercase) <= set(s.lower())

# 46. Write a Python program to convert a given string into a list of words.
def string_to_words(s):
    return s.split()

# 47. Write a Python program to lowercase the first n characters in a string.
def lowercase_first_n(s, n):
    if n > len(s):
        n = len(s)
    return s[:n].lower() + s[n:]

# 48. Write a Python program to swap commas and dots in a string.
def swap_comma_dot(s):
   s = s.replace(",", "TEMP")
   s = s.replace(".", ",")
   s = s.replace("TEMP", ".")
   return s


# 50. Write a Python program to split a string on the last occurrence of the delimiter.
def split_last_delim(s, delim):
    last = s.rfind(delim)
    if last == -1:
        return s[:-1]
    return [s[:last], s[last+1:]]

# 52. Write a Python program to print all permutations with a given repetition number of characters of a given string.
from itertools import product

def permutations_with_rep(s, r):
    return list(product(s, repeat=r))

# 53. Write a Python program to find the first repeated character in a given string.
def first_repeated(s):
    seen = set()
    for c in s:
        if c in seen:
            return c
        seen.add(c)
    return None

# 54. Write a Python program to find the first repeated character in a given string where the index of the first occurrence is smallest.
def first_repeated_smallest_index(s):
    return first_repeated(s)

# 55. Write a Python program to find the first repeated word in a given string.
def first_repeat_word(s):
    words = s.split()
    seen = set()
    for word in words:
        if word in seen:
            return word
        seen.add(word)
    return None

# 57. Write a Python program to remove spaces from a given string.
def remove_spaces(s):
    return s.replace(" ", "")

# 58. Write a Python program to move spaces to the front of a given string.
def move_spaces_front(s):
    spaces = "".join(c for c in s if c == " ")
    non_spaces = "".join(c for c in s if c != " ")
    return spaces + non_spaces

# 61. Write a Python program to remove duplicate characters from a given string.
def remove_duplicates(s):
    seen = set()
    result = []
    for c in s:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return "".join(result)

# 62. Write a Python program to compute the sum of the digits in a given string.
def sum_digits(s):
    return sum(int(c) for c in s if c.isdigit())

# 63. Write a Python program to remove leading zeros from an IP address.
def remove_leading_zeros_ip(ip):
    parts = ip.split(".")
    cleaned = [str(int(part)) for part in parts]
    return ".".join(cleaned)

# 64. Write a Python program to find the maximum length of consecutive 0's in a given binary string.
def max_consecutive_zeros(s):
    return max(len(seq) for seq in s.split("1")) if "0" in s else 0

# 67. Write a Python program to remove all consecutive duplicates of a given string
def remove_consecutive_duplicates(s):
    result = []
    for c in s:
        if not result or result[-1] != c:
            result.append(c)
    return "".join(result)

# 71. Write a Python program to move all spaces to the front of a given string in a single traversal.
def move_spaces_front_single(s):
    non_spaces = []
    space_count = 0
    for c in s:
        if c == " ":
            space_count += 1
        else:
            non_spaces.append(c)
    return " " * space_count + "".join(non_spaces)

# 72. Write a Python program to remove all characters except a specified character from a given string.
def keep_only_char(s, char):
    return "".join(c for c in s if c == char)

# 73. Write a Python program to count Uppercase, Lowercase, special characters and numeric values in a given string.
def count_types(s):
    upper = sum(1 for c in s if c.isupper())
    lower = sum(1 for c in s if c.islower())
    numeric = sum(1 for c in s if c.isdigit())
    special = len(s) - upper - lower - numeric
    return upper, lower, special, numeric

# 77. Write a Python program to count the number of non-empty substrings of a given string.
def count_non_empty_substrings(s):
    n = len(s)
    return n * (n + 1) // 2

# 78. Write a Python program to count characters at the same position in a given string (lower and uppercase characters) as in the English alphabet.
def count_same_position_as_alphabet(s):
    count = 0
    for i, c in enumerate(s.lower()):
        if ord(c) - ord("a") == i:
            count += 1
    return count

# 79. Write a Python program to find the smallest and largest words in a given string.
def smallest_largest_word(s):
    words = s.split()
    if not words:
        return None, None
    smallest = min(words, key=len)
    largest = max(words, key=len)
    return smallest, largest

# 80. Write a Python program to count the number of substrings with the same first and last characters in a given string.
def count_same_start_end_substrings(s):
    n = len(s)
    count = 0
    for i in range(n):
        for j in range(i, n):
            if s[i] == s[j]:
                count += 1
    return count

# 81. Write a Python program to determine the index of a given string at which a certain substring starts. If the substring is not found in the given string return 'Not found'.
def substring_index(s, sub):
    index = s.find(sub)
    if index == -1:
        return "Not found"
    return index

# 82. Write a Python program to wrap a given string into a paragraph with a given width.
import textwrap

def wrap_paragraph(s, width):
    return textwrap.fill(s, width)

# 84. Write a Python program to swap cases in a given string
def swap_case(s):
    return s.swapcase()