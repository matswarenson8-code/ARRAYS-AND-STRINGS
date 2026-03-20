from collections import Counter

def reverse_string(s):
    return s[::-1]

def char_frequency(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

if __name__ == "__main__":
    text = "orange"
    print("Original:", text)
    print("Reversed:", reverse_string(text))
    print("Freq (loop):", char_frequency(text))
    print("Freq (Counter):", Counter(text))