# 1️ Fibonacci Sequence Generator
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


# Test: print first 10 Fibonacci numbers
print("First 10 Fibonacci numbers:")
for num in fibonacci(10):
    print(num, end=" ")
print("\n")


# 2️ Prime Number Generator
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def prime_numbers(n):
    for num in range(2, n + 1):
        if is_prime(num):
            yield num


# Test: this print all prime numbers up to 100
print("Prime numbers up to 100:")
for p in prime_numbers(100):
    print(p, end=" ")
print("\n")


# 3️ Word Generator (from a string)
def word_generator(sentence):
    for word in sentence.split():
        yield word


# Test: generate words from a string
test_string = "The quick brown fox jumps over the lazy dog"
print("Words in the string:")
for w in word_generator(test_string):
    print(w)
print("\n")


# 4️ Unique Word Generator (from a list of strings)
def unique_word_generator(word_list):
    seen = set()
    for word in word_list:
        lower_word = word.lower()  # to make it case-insensitive
        if lower_word not in seen:
            seen.add(lower_word)
            yield word


# Test: generate unique words
words = ["The", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog"]
print("Unique words from the list:")
for uw in unique_word_generator(words):
    print(uw)
print("\n")


# 5️ Sublists of length n Generator
def sublist_generator(lst, n):
    for i in range(len(lst) - n + 1):
        yield lst[i:i + n]


# Test: generate all sublists of length 3
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Sublists of length 3:")
for s in sublist_generator(numbers, 3):
    print(s)
