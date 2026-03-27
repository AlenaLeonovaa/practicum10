def vowels_consonants(sentence):
    """Prints the number of vowels and consonants n a sentence"""
    vowels = 'аеёиоуыэюяАЕЁИОУЫЭЮЯ'
    consonants = 'бвгджзйклмнпрстфхцчшщъьБВГДЖЗЙКЛМНПРСТФХЦЧШЩЪЬ'

    summa_consonants = 0
    summa_vowels = 0

    for symbol in sentence:
        if symbol in vowels:
            summa_vowels += 1
        if symbol in consonants:
            summa_consonants += 1

    print(f"количество гласных: {summa_vowels}")
    print(f"количество согласных: {summa_consonants}")


if __name__ == "__main__":
    test_sentence = "Привет, мир! Как дела?"
    vowels_consonants(test_sentence)
