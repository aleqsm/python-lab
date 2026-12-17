import string


def count_vowels(text):
    vowels = set("aeiouyаеёиоуыэюя")
    total = 0
    for ch in text.lower():
        if ch in vowels:
            total += 1
    return total


def find_common_elements(first_list, second_list):
    second_set = set(second_list)
    seen = set()
    result = []
    for item in first_list:
        if item in second_set and item not in seen:
            seen.add(item)
            result.append(item)
    return result


def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def is_pangram(text, alphabet="abcdefghpspspspspsvbnvmxcijklmnopqrstuvwxyz"):
    letters = set(ch.lower() for ch in text if ch.isalpha())
    return set(ch.lower() for ch in alphabet).issubset(letters)


def group_by_length(words):
    grouped = {}
    for word in words:
        length = len(word)
        if length not in grouped:
            grouped[length] = []
        grouped[length].append(word)
    return grouped


def compress_string(text):
    if not text:
        return ""
    parts = []
    current = text[0]
    count = 1
    for ch in text[1:]:
        if ch == current:
            count += 1
        else:
            parts.append(f"{current}{count}")
            current = ch
            count = 1
    parts.append(f"{current}{count}")
    compressed = "".join(parts)
    if len(compressed) < len(text):
        return compressed
    return text


def is_strong_password(password):
    if len(password) < 8:
        return False
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    specials = set("!@#$%^&*()-_=+[]{}|;:',.<>?/`~")
    has_special = any(ch in specials for ch in password)
    return has_upper and has_lower and has_digit and has_special


def flatten_list(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def word_frequency(text):
    counts = {}
    for raw_word in text.split():
        word = raw_word.strip(string.punctuation + "«»—…").lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def divide_elements(numbers, divisor):
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю")
    return [x / divisor for x in numbers]
