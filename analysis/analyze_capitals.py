import fitz  # PyMuPDF
import re


def load_english_words():
    """Load English words from nltk corpus or fallback to a web-based list."""
    try:
        import nltk
        nltk.download('words', quiet=True)
        from nltk.corpus import words
        word_set = set(w.lower() for w in words.words())
        print(f"Loaded {len(word_set)} English words from NLTK")
        return word_set
    except ImportError:
        print("NLTK not available, using web-based word list...")
        try:
            import urllib.request
            url = "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"
            response = urllib.request.urlopen(url)
            words_text = response.read().decode('utf-8')
            word_set = set(w.strip().lower() for w in words_text.strip().split('\n') if w.strip())
            print(f"Loaded {len(word_set)} English words from web")
            return word_set
        except Exception as e:
            print(f"Error loading words: {e}")
            return set()


def extract_capitals_from_pdf(pdf_path):
    """Extract all capital letters from a PDF file."""
    doc = fitz.open(pdf_path)
    capitals = []
    
    print(f"--- Extracting capitals from: {pdf_path} ---")
    
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text")
        
        # Find all capital letters (A-Z)
        for char in text:
            if char.isupper() and char.isalpha():
                capitals.append(char)
    
    doc.close()
    return capitals


def find_english_words_in_sequence(sequence, english_words, min_length=3, max_length=15):
    """
    Scan through the sequence and find all English words.
    Returns a list of (position, word) tuples in order of appearance.
    Uses greedy matching - finds longest word at each position.
    """
    found_words = []
    sequence_lower = sequence.lower()
    sequence_len = len(sequence_lower)
    
    i = 0
    while i < sequence_len:
        best_word = None
        best_length = 0
        
        # Try to find the longest word starting at position i
        for length in range(min_length, min(max_length + 1, sequence_len - i + 1)):
            candidate = sequence_lower[i:i+length]
            if candidate in english_words:
                if length > best_length:
                    best_word = candidate
                    best_length = length
        
        if best_word:
            found_words.append((i, best_word))
            i += best_length  # Move past this word
        else:
            i += 1  # Move to next character
    
    return found_words


def find_all_words_at_each_position(sequence, english_words, min_length=3, max_length=15):
    """
    Find ALL possible words at every position (including overlapping).
    Useful for discovering hidden patterns.
    """
    found_words = []
    sequence_lower = sequence.lower()
    sequence_len = len(sequence_lower)
    
    for i in range(sequence_len):
        for length in range(min_length, min(max_length + 1, sequence_len - i + 1)):
            candidate = sequence_lower[i:i+length]
            if candidate in english_words:
                found_words.append((i, candidate))
    
    return found_words


def main():
    pdf_path = "HOL_OCR.pdf"
    output_file = "capitals_analysis.txt"
    
    # Extract all capital letters from PDF
    capitals = extract_capitals_from_pdf(pdf_path)
    capital_sequence = "".join(capitals)
    
    print(f"\nTotal capital letters found: {len(capitals)}")
    print(f"First 100 capitals: {capital_sequence[:100]}")
    
    # Load English words
    english_words = load_english_words()
    if not english_words:
        print("Failed to load English words dictionary")
        return
    
    # Find words (using greedy matching for cleaner output)
    print("\nSearching for English words (4+ letters) in capital letter sequence...")
    found_greedy = find_english_words_in_sequence(capital_sequence, english_words, min_length=4, max_length=15)
    
    # Also find all possible words for comprehensive analysis
    print("Finding all possible words (including overlaps)...")
    found_all = find_all_words_at_each_position(capital_sequence, english_words, min_length=4, max_length=15)
    
    # Find longer words (more significant)
    long_words = [(pos, word) for pos, word in found_all if len(word) >= 6]
    
    print(f"\nFound {len(found_greedy)} words (greedy matching)")
    print(f"Found {len(found_all)} total word occurrences (with overlaps)")
    print(f"Found {len(long_words)} words with 6+ letters")
    
    # Write results to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("CAPITAL LETTERS ANALYSIS - Hidden Words Search\n")
        f.write("=" * 60 + "\n\n")
        
        f.write(f"Source: {pdf_path}\n")
        f.write(f"Total capital letters: {len(capitals)}\n\n")
        
        f.write("-" * 60 + "\n")
        f.write("RAW CAPITAL LETTER SEQUENCE\n")
        f.write("-" * 60 + "\n\n")
        f.write(capital_sequence + "\n\n")
        
        f.write("-" * 60 + "\n")
        f.write("FORMATTED (chunks of 50 for readability)\n")
        f.write("-" * 60 + "\n\n")
        formatted = "\n".join([capital_sequence[i:i+50] for i in range(0, len(capital_sequence), 50)])
        f.write(formatted + "\n\n")
        
        f.write("=" * 60 + "\n")
        f.write(f"WORDS FOUND (Greedy Matching) - {len(found_greedy)} words\n")
        f.write("=" * 60 + "\n\n")
        
        for position, word in found_greedy:
            f.write(f"Position {position:6d}: {word}\n")
        
        f.write("\n" + "-" * 60 + "\n")
        f.write("Words in sequence:\n\n")
        words_only = [word for _, word in found_greedy]
        f.write(" ".join(words_only) + "\n")
        
        f.write("\n" + "=" * 60 + "\n")
        f.write(f"SIGNIFICANT WORDS (6+ letters) - {len(long_words)} words\n")
        f.write("=" * 60 + "\n\n")
        
        # Sort by word length (longest first)
        long_words_sorted = sorted(long_words, key=lambda x: len(x[1]), reverse=True)
        for position, word in long_words_sorted:
            f.write(f"Position {position:6d}: {word} ({len(word)} letters)\n")
        
        # Count word frequencies
        word_freq = {}
        for _, word in found_all:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        f.write("\n" + "=" * 60 + "\n")
        f.write("WORD FREQUENCY (most common)\n")
        f.write("=" * 60 + "\n\n")
        
        sorted_freq = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:50]
        for word, count in sorted_freq:
            f.write(f"{word}: {count} occurrences\n")
    
    print(f"\nResults saved to: {output_file}")
    
    # Print preview
    print("\n" + "=" * 50)
    print("PREVIEW - First 30 words found (greedy):")
    print("=" * 50)
    for i, (pos, word) in enumerate(found_greedy[:30]):
        print(f"  {word}", end="")
        if (i + 1) % 10 == 0:
            print()
    
    print("\n\n" + "=" * 50)
    print("SIGNIFICANT WORDS (6+ letters, top 20 by length):")
    print("=" * 50)
    for pos, word in long_words_sorted[:20]:
        print(f"  Position {pos}: {word}")


if __name__ == "__main__":
    main()

