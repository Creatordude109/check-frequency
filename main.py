def word_frequency(text):
    """Return a dictionary mapping each word to its frequency."""
    words = text.split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def main():
    print("=== Basic Frequency Counter ===")
    sample = input("Enter some text: ")
    if not sample:
        print("No text entered. Exiting.")
        return

    wfreq = word_frequency(sample)

    print("\nWord frequency:")
    for word, count in wfreq.items():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
