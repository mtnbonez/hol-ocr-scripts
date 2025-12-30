import fitz  # PyMuPDF
import re
from collections import Counter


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


def extract_capitals_with_pages(pdf_path):
    """Extract all capital letters from PDF with page tracking."""
    doc = fitz.open(pdf_path)
    capitals = []  # List of (char, page_num)
    page_boundaries = [0]  # Track where each page starts in the sequence
    
    print(f"--- Extracting capitals from: {pdf_path} ---")
    
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text")
        page_start = len(capitals)
        
        for char in text:
            if char.isupper() and char.isalpha():
                capitals.append((char, page_num))
        
        page_boundaries.append(len(capitals))
        
        if page_num % 50 == 0:
            print(f"  Processed page {page_num}...")
    
    doc.close()
    return capitals, page_boundaries


def get_page_for_position(position, capitals):
    """Get the page number for a given position in the sequence."""
    if position < len(capitals):
        return capitals[position][1]
    return -1


def find_english_words_with_pages(capitals, english_words, min_length=4, max_length=15):
    """Find English words in the capital sequence with page information."""
    sequence = "".join(char for char, _ in capitals)
    sequence_lower = sequence.lower()
    found_words = []
    
    i = 0
    while i < len(sequence_lower):
        best_word = None
        best_length = 0
        
        for length in range(min_length, min(max_length + 1, len(sequence_lower) - i + 1)):
            candidate = sequence_lower[i:i+length]
            if candidate in english_words:
                if length > best_length:
                    best_word = candidate
                    best_length = length
        
        if best_word:
            page = get_page_for_position(i, capitals)
            found_words.append((i, best_word, page))
            i += best_length
        else:
            i += 1
    
    return found_words


def find_all_words_with_pages(capitals, english_words, min_length=4, max_length=15):
    """Find ALL possible words (including overlapping) with page info."""
    sequence = "".join(char for char, _ in capitals)
    sequence_lower = sequence.lower()
    found_words = []
    
    for i in range(len(sequence_lower)):
        for length in range(min_length, min(max_length + 1, len(sequence_lower) - i + 1)):
            candidate = sequence_lower[i:i+length]
            if candidate in english_words:
                page = get_page_for_position(i, capitals)
                found_words.append((i, candidate, page))
    
    return found_words


def find_patterns_with_pages(capitals):
    """Find interesting patterns with page information."""
    sequence = "".join(char for char, _ in capitals)
    patterns_found = []
    
    # Specific patterns to look for
    interesting_patterns = [
        'CLICKCLICKCLICK', 'CLICK',
        'BULLSHIT', 'FUCKYOU', 'FUCK',
        'CONSIDERINGSUICIDE', 'CONSIDERING', 'SUICIDE',
        'HOLLOWAY', 'HOLLOW',
        'ESCAPE', 'VALUABLES', 'VALUABLE',
        'POSTEXPOSUREEFFECTSRATING', 'EXPOSURE',
        'ENDOFINTERVIEW', 'INTERVIEW',
        'NEWDIRECTOR', 'DIRECTOR',
        'JOHNNYTRUANT', 'JOHNNY', 'TRUANT',
        'DNE', 'TFHMH', 'TNR',
        'HOUSE', 'MARK', 'ZAMPANO', 'NAVIDSON',
        'MINOTAUR', 'LABYRINTH', 'DARKNESS', 'ECHO',
        'MONSTER', 'FEAR', 'DEATH', 'LOST',
        'HELP', 'SAVE', 'TRAPPED', 'ALONE'
    ]
    
    for pattern in interesting_patterns:
        start = 0
        while True:
            pos = sequence.find(pattern, start)
            if pos == -1:
                break
            page = get_page_for_position(pos, capitals)
            patterns_found.append((pattern, pos, page))
            start = pos + 1
    
    return patterns_found


def find_letter_runs_with_pages(capitals, min_run=5):
    """Find runs of same letter with page info."""
    sequence = "".join(char for char, _ in capitals)
    runs = []
    
    i = 0
    while i < len(sequence):
        char = sequence[i]
        run_length = 1
        while i + run_length < len(sequence) and sequence[i + run_length] == char:
            run_length += 1
        if run_length >= min_run:
            page = get_page_for_position(i, capitals)
            runs.append((i, char, run_length, page))
        i += run_length
    
    return runs


def main():
    pdf_path = "HOL_OCR.pdf"
    output_file = "capitals_with_pages.txt"
    
    # Extract capitals with page tracking
    print("Extracting capitals with page tracking...")
    capitals, page_boundaries = extract_capitals_with_pages(pdf_path)
    sequence = "".join(char for char, _ in capitals)
    
    print(f"\nTotal capital letters: {len(capitals)}")
    print(f"Total pages: {len(page_boundaries) - 1}")
    
    # Load English words
    english_words = load_english_words()
    if not english_words:
        print("Failed to load English words dictionary")
        return
    
    # Find words
    print("\nSearching for English words...")
    found_greedy = find_english_words_with_pages(capitals, english_words, min_length=4)
    found_all = find_all_words_with_pages(capitals, english_words, min_length=4)
    
    # Find significant words (6+ letters)
    long_words = [(pos, word, page) for pos, word, page in found_all if len(word) >= 6]
    
    # Find specific patterns
    print("Finding notable patterns...")
    patterns = find_patterns_with_pages(capitals)
    
    # Find letter runs
    runs = find_letter_runs_with_pages(capitals, min_run=10)
    
    print(f"\nFound {len(found_greedy)} words (greedy matching)")
    print(f"Found {len(long_words)} significant words (6+ letters)")
    print(f"Found {len(patterns)} pattern matches")
    
    # Write results
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("CAPITAL LETTERS ANALYSIS WITH PAGE NUMBERS\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"Source: {pdf_path}\n")
        f.write(f"Total capital letters: {len(capitals)}\n")
        f.write(f"Total pages in PDF: {len(page_boundaries) - 1}\n\n")
        
        # Notable patterns section
        f.write("=" * 70 + "\n")
        f.write("NOTABLE PATTERNS FOUND (with page numbers)\n")
        f.write("=" * 70 + "\n\n")
        
        # Group patterns by pattern text
        pattern_groups = {}
        for pattern, pos, page in patterns:
            if pattern not in pattern_groups:
                pattern_groups[pattern] = []
            pattern_groups[pattern].append((pos, page))
        
        # Sort by significance (longer patterns first, then by occurrence count)
        sorted_patterns = sorted(pattern_groups.items(), 
                                key=lambda x: (len(x[0]), len(x[1])), 
                                reverse=True)
        
        for pattern, occurrences in sorted_patterns:
            f.write(f"\n'{pattern}' - {len(occurrences)} occurrence(s):\n")
            for pos, page in occurrences[:10]:  # Limit to first 10
                context_start = max(0, pos - 15)
                context_end = min(len(sequence), pos + len(pattern) + 15)
                context = sequence[context_start:context_end]
                f.write(f"  Page {page:>4}, Position {pos:>6}: ...{context}...\n")
            if len(occurrences) > 10:
                f.write(f"  ... and {len(occurrences) - 10} more\n")
        
        # Significant words section
        f.write("\n" + "=" * 70 + "\n")
        f.write("SIGNIFICANT WORDS (6+ letters) - Sorted by Length\n")
        f.write("=" * 70 + "\n\n")
        
        # Sort by length then alphabetically
        long_words_sorted = sorted(long_words, key=lambda x: (-len(x[1]), x[1]))
        
        # Remove duplicates while keeping page info
        seen = set()
        unique_long_words = []
        for pos, word, page in long_words_sorted:
            if word not in seen:
                unique_long_words.append((pos, word, page))
                seen.add(word)
        
        for pos, word, page in unique_long_words[:100]:
            f.write(f"Page {page:>4}: '{word}' ({len(word)} letters) at position {pos}\n")
        
        # Letter runs section
        f.write("\n" + "=" * 70 + "\n")
        f.write("LETTER RUNS (10+ consecutive same letter)\n")
        f.write("=" * 70 + "\n\n")
        
        for pos, char, run_length, page in sorted(runs, key=lambda x: -x[2])[:30]:
            f.write(f"Page {page:>4}: '{char}' x {run_length} times at position {pos}\n")
        
        # All words by page
        f.write("\n" + "=" * 70 + "\n")
        f.write("ALL WORDS FOUND (Greedy) - Organized by Page\n")
        f.write("=" * 70 + "\n\n")
        
        # Group by page
        words_by_page = {}
        for pos, word, page in found_greedy:
            if page not in words_by_page:
                words_by_page[page] = []
            words_by_page[page].append((pos, word))
        
        for page in sorted(words_by_page.keys()):
            words = words_by_page[page]
            f.write(f"\n--- Page {page} ({len(words)} words) ---\n")
            word_list = [word for _, word in words]
            f.write(" ".join(word_list) + "\n")
    
    print(f"\nResults saved to: {output_file}")
    
    # Print highlights
    print("\n" + "=" * 60)
    print("🔥 MOST INTERESTING FINDS (with page numbers):")
    print("=" * 60)
    
    highlight_patterns = [
        'CONSIDERINGSUICIDE', 'CONSIDERING', 'SUICIDE',
        'CLICKCLICKCLICK', 'CLICK',
        'JOHNNYTRUANT', 'JOHNNY', 'TRUANT',
        'HOLLOWAY', 'HOLLOW',
        'BULLSHIT', 'FUCKYOU', 'FUCK',
        'ESCAPE', 'INTERVIEW', 'DIRECTOR',
        'EXPOSURE', 'VALUABLES'
    ]
    
    printed = set()
    for pattern, pos, page in patterns:
        if pattern in highlight_patterns and pattern not in printed:
            print(f"  Page {page:>4}: {pattern}")
            printed.add(pattern)
    
    print("\n" + "=" * 60)
    print("Long letter runs:")
    print("=" * 60)
    for pos, char, run_length, page in sorted(runs, key=lambda x: -x[2])[:5]:
        print(f"  Page {page:>4}: '{char}' repeated {run_length} times")


if __name__ == "__main__":
    main()

