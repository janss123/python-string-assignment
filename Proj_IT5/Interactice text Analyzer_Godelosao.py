print("Please enter a sentence or word!")
sentence = input()

while True:
    print("\nChoose an operation.\n\n1. Reverse the sentence \n2. Count vowels \n3. Check if palindrome"
        "\n4. Find and replace a word \n5. Format (title case) \n6. Split into words"
        "\n7. Word frequency counter \n8. Swap case \n9. Exit\n")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice, try again.")
        continue

    choice = int(choice)

    if choice == 0:
        sentence = input("Enter a new sentence: ")

    elif choice == 1:
        print("Reversed:", sentence[::-1])

    elif choice == 2:
        vowels = "aeiouAEIOU"
        count = sum(1 for ch in sentence if ch in vowels)
        print("Number of vowels:", count)

    elif choice == 3:
        cleaned = sentence.replace(" ", "").lower()
        if cleaned == cleaned[::-1]:
            print("The sentence IS a palindrome.")
        else:
            print("The sentence is NOT a palindrome.")

    elif choice == 4:
        find_word = input("Enter the word to find: ")
        replace_word = input("Enter the replacement: ")
        new_sentence = sentence.replace(find_word, replace_word)
        print("Updated sentence:", new_sentence)
        sentence = new_sentence

    elif choice == 5:
        print("Title case:", sentence.title())

    elif choice == 6:
        words = sentence.split()
        print("Split into words:", words)

    elif choice == 7:
        words = sentence.lower().split()
        freq = {}
        for w in words:
            freq[w] = freq.get(w, 0) + 1
        print("Word frequency:")
        for word, count in freq.items():
            print(word, ":", count)

    elif choice == 8:
        print("Swap case:", sentence.swapcase())

    elif choice == 9:
        print("Thank you!")
        break

    else:
        print("Invalid choice, try again.")
