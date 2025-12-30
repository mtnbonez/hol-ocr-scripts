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


def extract_mid_sentence_capitals(pdf_path):
    """
    Extract capital letters that appear MID-SENTENCE only.
    Filters out:
    - First letter after sentence-ending punctuation (. ! ?)
    - First letter of new lines/paragraphs
    - First letter after colons and semicolons
    """
    doc = fitz.open(pdf_path)
    capitals = []  # List of (char, page_num, is_filtered_reason)
    
    print(f"--- Extracting MID-SENTENCE capitals from: {pdf_path} ---")
    
    total_caps = 0
    filtered_sentence_start = 0
    filtered_line_start = 0
    
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text")
        
        # Track position context
        i = 0
        while i < len(text):
            char = text[i]
            
            if char.isupper() and char.isalpha():
                total_caps += 1
                
                # Check if this capital starts a sentence or line
                is_sentence_start = False
                is_line_start = False
                
                # Look backwards to find context
                j = i - 1
                found_context = False
                
                while j >= 0 and not found_context:
                    prev_char = text[j]
                    
                    # Skip whitespace to find the real previous character
                    if prev_char in ' \t':
                        j -= 1
                        continue
                    
                    # Check for sentence-ending punctuation
                    if prev_char in '.!?':
                        is_sentence_start = True
                        found_context = True
                    # Check for newline (paragraph/line start)
                    elif prev_char == '\n':
                        is_line_start = True
                        found_context = True
                    # Check for colon/semicolon (often starts a new clause)
                    elif prev_char in ':;':
                        is_sentence_start = True
                        found_context = True
                    # Check for opening quotes/parens after punctuation
                    elif prev_char in '"\'([':
                        # Look further back
                        j -= 1
                        continue
                    else:
                        # Found a regular character - this is mid-sentence
                        found_context = True
                
                # If we're at the start of text, treat as line start
                if j < 0:
                    is_line_start = True
                
                # Only include if NOT a sentence/line start
                if is_sentence_start:
                    filtered_sentence_start += 1
                elif is_line_start:
                    filtered_line_start += 1
                else:
                    capitals.append((char, page_num))
            
            i += 1
        
        if page_num % 100 == 0:
            print(f"  Processed page {page_num}...")
    
    doc.close()
    
    print(f"\n  Total capitals found: {total_caps}")
    print(f"  Filtered (sentence starts): {filtered_sentence_start}")
    print(f"  Filtered (line/paragraph starts): {filtered_line_start}")
    print(f"  Remaining mid-sentence capitals: {len(capitals)}")
    
    return capitals


def get_page_for_position(position, capitals):
    """Get the page number for a given position."""
    if position < len(capitals):
        return capitals[position][1]
    return -1


def find_words_with_pages(capitals, english_words, min_length=4, max_length=15):
    """Find English words with page information."""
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
    """Find ALL possible words with page info."""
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
        'HELP', 'SAVE', 'TRAPPED', 'ALONE',
        'SECRET', 'HIDDEN', 'MESSAGE', 'CODE',
        'LOVE', 'HATE', 'PAIN', 'HOPE'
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


def letter_frequency_analysis(sequence):
    """Analyze letter frequency compared to typical English."""
    english_freq = {
        'E': 12.7, 'T': 9.1, 'A': 8.2, 'O': 7.5, 'I': 7.0, 'N': 6.7, 'S': 6.3,
        'H': 6.1, 'R': 6.0, 'D': 4.3, 'L': 4.0, 'C': 2.8, 'U': 2.8, 'M': 2.4,
        'W': 2.4, 'F': 2.2, 'G': 2.0, 'Y': 2.0, 'P': 1.9, 'B': 1.5, 'V': 1.0,
        'K': 0.8, 'J': 0.15, 'X': 0.15, 'Q': 0.10, 'Z': 0.07
    }
    
    counter = Counter(sequence)
    total = len(sequence)
    
    deviations = []
    for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        actual = (counter.get(letter, 0) / total) * 100 if total > 0 else 0
        expected = english_freq.get(letter, 0.5)
        deviation = actual - expected
        deviations.append((letter, actual, expected, deviation))
    
    deviations.sort(key=lambda x: abs(x[3]), reverse=True)
    return deviations


def main():
    pdf_path = "HOL_OCR.pdf"
    output_file = "capitals_filtered.txt"
    
    # Extract only mid-sentence capitals
    print("Extracting MID-SENTENCE capitals only...")
    capitals = extract_mid_sentence_capitals(pdf_path)
    sequence = "".join(char for char, _ in capitals)
    
    print(f"\nFiltered capital sequence length: {len(sequence)}")
    
    # Load English words
    english_words = load_english_words()
    if not english_words:
        print("Failed to load English words dictionary")
        return
    
    # Find words
    print("\nSearching for English words...")
    found_greedy = find_words_with_pages(capitals, english_words, min_length=4)
    found_all = find_all_words_with_pages(capitals, english_words, min_length=4)
    
    # Find significant words (6+ letters)
    long_words = [(pos, word, page) for pos, word, page in found_all if len(word) >= 6]
    
    # Find patterns
    print("Finding notable patterns...")
    patterns = find_patterns_with_pages(capitals)
    
    # Find letter runs
    runs = find_letter_runs_with_pages(capitals, min_run=5)
    
    # Letter frequency
    deviations = letter_frequency_analysis(sequence)
    
    print(f"\nFound {len(found_greedy)} words (greedy matching)")
    print(f"Found {len(long_words)} significant words (6+ letters)")
    print(f"Found {len(patterns)} pattern matches")
    
    # Write results
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("FILTERED CAPITAL LETTERS ANALYSIS\n")
        f.write("(Excludes sentence-starting and line-starting capitals)\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"Source: {pdf_path}\n")
        f.write(f"Mid-sentence capitals only: {len(capitals)}\n\n")
        
        # Letter frequency
        f.write("-" * 70 + "\n")
        f.write("LETTER FREQUENCY DEVIATION FROM TYPICAL ENGLISH\n")
        f.write("-" * 70 + "\n\n")
        
        f.write(f"{'Letter':<8} {'Actual%':<10} {'Expected%':<12} {'Deviation':<10}\n")
        f.write("-" * 45 + "\n")
        for letter, actual, expected, dev in deviations[:15]:
            f.write(f"{letter:<8} {actual:>6.2f}%    {expected:>6.2f}%      {dev:>+6.2f}%\n")
        
        # Raw sequence (chunked)
        f.write("\n" + "-" * 70 + "\n")
        f.write("RAW FILTERED SEQUENCE (first 2000 chars, chunks of 50)\n")
        f.write("-" * 70 + "\n\n")
        
        for i in range(0, min(2000, len(sequence)), 50):
            f.write(f"{sequence[i:i+50]}\n")
        
        # Notable patterns
        f.write("\n" + "=" * 70 + "\n")
        f.write("NOTABLE PATTERNS FOUND (with page numbers)\n")
        f.write("=" * 70 + "\n\n")
        
        pattern_groups = {}
        for pattern, pos, page in patterns:
            if pattern not in pattern_groups:
                pattern_groups[pattern] = []
            pattern_groups[pattern].append((pos, page))
        
        sorted_patterns = sorted(pattern_groups.items(), 
                                key=lambda x: (len(x[0]), len(x[1])), 
                                reverse=True)
        
        for pattern, occurrences in sorted_patterns:
            f.write(f"\n'{pattern}' - {len(occurrences)} occurrence(s):\n")
            for pos, page in occurrences[:10]:
                context_start = max(0, pos - 15)
                context_end = min(len(sequence), pos + len(pattern) + 15)
                context = sequence[context_start:context_end]
                f.write(f"  Page {page:>4}, Position {pos:>6}: ...{context}...\n")
        
        # Significant words
        f.write("\n" + "=" * 70 + "\n")
        f.write("SIGNIFICANT WORDS (6+ letters) - Sorted by Length\n")
        f.write("=" * 70 + "\n\n")
        
        long_words_sorted = sorted(long_words, key=lambda x: (-len(x[1]), x[1]))
        seen = set()
        unique_long_words = []
        for pos, word, page in long_words_sorted:
            if word not in seen:
                unique_long_words.append((pos, word, page))
                seen.add(word)
        
        for pos, word, page in unique_long_words[:100]:
            f.write(f"Page {page:>4}: '{word}' ({len(word)} letters) at position {pos}\n")
        
        # Letter runs
        f.write("\n" + "=" * 70 + "\n")
        f.write("LETTER RUNS (5+ consecutive same letter)\n")
        f.write("=" * 70 + "\n\n")
        
        for pos, char, run_length, page in sorted(runs, key=lambda x: -x[2])[:30]:
            context_start = max(0, pos - 10)
            context_end = min(len(sequence), pos + run_length + 10)
            context = sequence[context_start:context_end]
            f.write(f"Page {page:>4}: '{char}' x {run_length} times at position {pos}\n")
            f.write(f"         Context: ...{context}...\n\n")
        
        # Words by page
        f.write("\n" + "=" * 70 + "\n")
        f.write("ALL WORDS FOUND - Organized by Page\n")
        f.write("=" * 70 + "\n\n")
        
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
    print("INTERESTING FINDS (FILTERED - mid-sentence caps only):")
    print("=" * 60)
    
    highlight_patterns = [
        'CONSIDERINGSUICIDE', 'CONSIDERING', 'SUICIDE',
        'CLICKCLICKCLICK', 'CLICK',
        'JOHNNYTRUANT', 'JOHNNY', 'TRUANT',
        'HOLLOWAY', 'HOLLOW',
        'BULLSHIT', 'FUCKYOU', 'FUCK',
        'ESCAPE', 'INTERVIEW', 'DIRECTOR',
        'EXPOSURE', 'VALUABLES', 'NEWDIRECTOR'
    ]
    
    printed = set()
    for pattern, pos, page in patterns:
        if pattern in highlight_patterns and pattern not in printed:
            print(f"  Page {page:>4}: {pattern}")
            printed.add(pattern)
    
    if not printed:
        print("  (None of the highlight patterns found in filtered results)")
    
    print("\nLetter frequency anomalies (top 5):")
    for letter, actual, expected, dev in deviations[:5]:
        print(f"  {letter}: {actual:.2f}% (expected {expected:.2f}%, deviation {dev:+.2f}%)")


if __name__ == "__main__":
    main()

