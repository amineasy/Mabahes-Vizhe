import string
from collections import Counter


def analyze(text):
    # تعداد کلمات (حروف کوچک و بدون علائم نگارشی)
    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()
    words = cleaned.split()

    # تعداد کاراکترها (با فاصله)
    char_count = len(text)

    # پرتکرارترین کاراکتر (بدون در نظر گرفتن فاصله)
    chars = Counter(c for c in text if not c.isspace())
    most_common = chars.most_common(1)[0] if chars else None

    # تکرار هر کلمه
    word_freq = Counter(words)

    return len(words), char_count, most_common, word_freq


if __name__ == "__main__":
    text = input("Enter a string: ")
    n_words, n_chars, most_common, word_freq = analyze(text)

    print(f"1) Number of words     : {n_words}")
    print(f"2) Number of characters: {n_chars}")
    if most_common:
        print(f"3) Most frequent char  : '{most_common[0]}' ({most_common[1]} times)")
    else:
        print("3) Most frequent char  : -")
    print("4) Word frequencies:")
    for word, count in word_freq.items():
        print(f"   {word}: {count}")