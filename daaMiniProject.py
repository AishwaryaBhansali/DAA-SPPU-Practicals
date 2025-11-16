# ------------------------------
# Naive String Matching Algorithm
# ------------------------------
def naive_search(text, pattern):
    n = len(text)
    m = len(pattern)
    matches = []

    # Check every window of length m
    for i in range(n - m + 1):
        # Compare substring directly
        if text[i:i+m] == pattern:
            matches.append(i)
    return matches


# ------------------------------
# Rabin-Karp Algorithm
# ------------------------------
def rabin_karp(text, pattern, d=256, q=101):
    n = len(text)
    m = len(pattern)
    p_hash = 0   # hash for pattern
    t_hash = 0   # hash for text window
    h = 1
    matches = []

    # Precompute h = d^(m-1) % q (weight for leftmost char)
    for _ in range(m - 1):
        h = (h * d) % q

    # Initial hash of pattern and first window
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # Slide the pattern over text
    for i in range(n - m + 1):
        # If hash matches, verify characters
        if p_hash == t_hash:
            if text[i:i+m] == pattern:
                matches.append(i)

        # Compute rolling hash for next window
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i+m])) % q
            if t_hash < 0:
                t_hash += q

    return matches


# ------------------------------
# Main Function (with user input)
# ------------------------------
def main():
    # Take user input
    text = input("Enter the text: ")
    pattern = input("Enter the pattern to search: ")

    print("\nText:    ", text)
    print("Pattern: ", pattern)
    print()

    # Naive search
    naive_result = naive_search(text, pattern)
    print("Naive Search Matches at indices:", naive_result)

    # Rabin-Karp search
    rk_result = rabin_karp(text, pattern)
    print("Rabin-Karp Matches at indices:", rk_result)



if __name__ == "__main__":
    main()
