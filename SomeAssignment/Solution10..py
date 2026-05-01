def count_vowels_consonants(word):
    vowels = "aeiouAEIOU"
    v_count = 0
    c_count = 0
    for ch in word:
        if ch.isalpha():
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1
    print("vowel :", v_count)
    print("Consonants:", c_count)

word = input("Enter a word: ")
count_vowels_consonants(word)
