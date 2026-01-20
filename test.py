# Check if a string is a palindrome

def is_palindrome(text):
    # Remove spaces and convert to lowercase
    text = text.replace(" ", "").lower()
    # Check if the string is the same forwards and backwards
    return text == text[::-1]

# Example usage
word = input("Enter a word or phrase: ")

if is_palindrome(word):
    print(f"'{word}' is a palindrome!")
else:
    print(f"'{word}' is not a palindrome.")
