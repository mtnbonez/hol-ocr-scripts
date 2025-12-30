import re
import argparse

# Common 2-3 letter words used in everyday English conversation
# Filtered to remove obscure/archaic words
COMMON_SHORT_WORDS = {
    # 2-letter words
    'an', 'as', 'at', 'be', 'by', 'do', 'go', 'he', 'if', 'in', 'is', 'it',
    'me', 'my', 'no', 'of', 'on', 'or', 'so', 'to', 'up', 'us', 'we', 'am',
    'ah', 'hi', 'oh', 'ok', 'tv', 'ad', 'id',
    # 3-letter words
    'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'had',
    'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his',
    'how', 'its', 'may', 'new', 'now', 'old', 'see', 'two', 'way', 'who',
    'boy', 'did', 'she', 'too', 'use', 'act', 'add', 'age', 'ago', 'aid',
    'aim', 'air', 'any', 'arm', 'art', 'ask', 'ate', 'bad', 'bag', 'bed',
    'big', 'bit', 'box', 'bus', 'buy', 'car', 'cat', 'cup', 'cut', 'dad',
    'die', 'dog', 'dry', 'due', 'ear', 'eat', 'egg', 'end', 'era', 'eye',
    'far', 'fat', 'few', 'fit', 'fix', 'fly', 'fun', 'gas', 'got', 'gun',
    'guy', 'hat', 'hey', 'hit', 'hot', 'ice', 'ill', 'job', 'joy', 'key',
    'kid', 'law', 'lay', 'led', 'leg', 'let', 'lie', 'lip', 'lot', 'low',
    'mad', 'man', 'map', 'men', 'met', 'mix', 'mom', 'mrs', 'mud', 'net',
    'nor', 'odd', 'off', 'oil', 'own', 'pay', 'per', 'pet', 'pie', 'pig',
    'pop', 'pot', 'put', 'ran', 'raw', 'red', 'rid', 'row', 'run', 'sad',
    'sat', 'saw', 'say', 'sea', 'set', 'sex', 'sir', 'sit', 'six', 'sky',
    'son', 'sun', 'tax', 'tea', 'ten', 'tie', 'tip', 'tom', 'top', 'toy',
    'try', 'van', 'war', 'wet', 'why', 'win', 'won', 'yes', 'yet', 'ago',
    'bed', 'cup', 'dog', 'fan', 'fun', 'god', 'hat', 'inn', 'jam', 'kit',
    'lap', 'log', 'map', 'nap', 'oak', 'pan', 'rag', 'sad', 'tab', 'wax',
    'zoo', 'bar', 'cab', 'den', 'elm', 'fig', 'gum', 'hop', 'ink', 'jar',
    'keg', 'lid', 'mob', 'nod', 'orb', 'pea', 'rib', 'sob', 'tub', 'urn',
    'vet', 'web', 'yam', 'zap', 'bee', 'cot', 'dim', 'eel', 'fog', 'gem',
    'hen', 'ivy', 'jog', 'kin', 'log', 'mat', 'nun', 'owl', 'pin', 'rot',
    'sip', 'tan', 'vow', 'wig', 'yep', 'zip', 'ace', 'bow', 'cow', 'dip',
    'fad', 'gap', 'hug', 'jab', 'lab', 'mop', 'nub', 'pad', 'ram', 'sap',
    'tag', 'wag', 'yak', 'ban', 'cap', 'dub', 'fib', 'gut', 'hut', 'jot',
    'lad', 'mug', 'nut', 'pup', 'rub', 'sub', 'tug', 'wit', 'bud', 'cub',
    'dug', 'fin', 'hub', 'jug', 'lug', 'pun', 'rut', 'sum', 'tux', 'ash',
    'bat', 'cod', 'dot', 'elf', 'foe', 'gal', 'hog', 'imp', 'jig', 'koi',
    'lob', 'mow', 'nit', 'opt', 'pat', 'rip', 'sow', 'tot', 'vat', 'yell'
}

def load_english_words(use_common_short=True):
    """Load English words from nltk corpus or fallback to a basic set.
    
    If use_common_short=True, 2-3 letter words are filtered to only common ones.
    """
    try:
        import nltk
        nltk.download('words', quiet=True)
        from nltk.corpus import words
        word_set = set(w.lower() for w in words.words())
        print(f"Loaded {len(word_set)} English words from NLTK")
    except ImportError:
        print("NLTK not available, using web-based word list...")
        # Fallback: use requests to get a word list
        try:
            import urllib.request
            url = "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"
            response = urllib.request.urlopen(url)
            words_text = response.read().decode('utf-8')
            # Strip \r and other whitespace from each word
            word_set = set(w.strip().lower() for w in words_text.strip().split('\n') if w.strip())
            print(f"Loaded {len(word_set)} English words from web")
        except Exception as e:
            print(f"Error loading words: {e}")
            return set()
    
    if use_common_short:
        # Filter: keep only common 2-3 letter words, keep all 4+ letter words
        filtered_set = set()
        for word in word_set:
            if len(word) <= 3:
                if word in COMMON_SHORT_WORDS:
                    filtered_set.add(word)
            else:
                filtered_set.add(word)
        # Also add any common short words that might not be in the main dictionary
        filtered_set.update(COMMON_SHORT_WORDS)
        print(f"After filtering short words: {len(filtered_set)} words (using {len(COMMON_SHORT_WORDS)} common 2-3 letter words)")
        return filtered_set
    
    return word_set

def find_words_greedy(sequence, english_words, min_length=3, max_length=15):
    """
    GREEDY MODE: Find longest word at each position, skip past it.
    Non-overlapping - each character used only once.
    Returns a list of (position, word) tuples in order of appearance.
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

def find_words_overlapping(sequence, english_words, min_length=3, max_length=15):
    """
    OVERLAPPING MODE: Find ALL words at every position.
    Characters can be reused across multiple words.
    Returns a list of (position, word) tuples in order of appearance.
    """
    found_words = []
    sequence_lower = sequence.lower()
    sequence_len = len(sequence_lower)
    
    # Check every position for all possible words
    for i in range(sequence_len):
        # Try all lengths at this position
        for length in range(min_length, min(max_length + 1, sequence_len - i + 1)):
            candidate = sequence_lower[i:i+length]
            if candidate in english_words:
                found_words.append((i, candidate))
    
    return found_words

def main():
    import json
    import os
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Find English words in acrostic sequence')
    parser.add_argument('--mode', choices=['greedy', 'overlapping'], default='greedy',
                        help='Search mode: greedy (non-overlapping, default) or overlapping (find ALL words)')
    parser.add_argument('--min-length', type=int, default=2,
                        help='Minimum word length (default: 2)')
    parser.add_argument('--all-words', action='store_true',
                        help='Include ALL dictionary words for 2-3 letters (not just common ones)')
    parser.add_argument('--max-length', type=int, default=15,
                        help='Maximum word length (default: 15)')
    args = parser.parse_args()
    
    # Set up paths relative to script location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, '..', 'data')
    output_dir = os.path.join(script_dir, '..', 'output')
    
    print(f"\n{'='*60}")
    print(f"  WORD FINDER - Mode: {args.mode.upper()}")
    print(f"  Min length: {args.min_length}, Max length: {args.max_length}")
    short_word_mode = "ALL dictionary words" if args.all_words else "COMMON words only"
    print(f"  Short words (2-3 letters): {short_word_mode}")
    print(f"{'='*60}\n")
    
    # Read the acrostic output
    acrostic_path = os.path.join(output_dir, 'acrostic_output.txt')
    with open(acrostic_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract just the raw sequence (it's on line index 4)
    lines = content.split('\n')
    sequence = lines[4].strip() if len(lines) > 4 else ""
    
    if not sequence:
        print("Could not find the sequence in acrostic_output.txt")
        return
    
    print(f"Sequence length: {len(sequence)} characters")
    
    # Load page map if available
    page_map = None
    page_map_path = os.path.join(data_dir, 'page_map.json')
    if os.path.exists(page_map_path):
        with open(page_map_path, 'r', encoding='utf-8') as f:
            page_map = json.load(f)
        print(f"Loaded page mapping for {len(page_map)} characters")
    else:
        print("Warning: page_map.json not found. Run first_character.py to generate it.")
    
    # Load source words if available
    source_words = None
    source_words_path = os.path.join(data_dir, 'source_words.json')
    if os.path.exists(source_words_path):
        with open(source_words_path, 'r', encoding='utf-8') as f:
            source_words = json.load(f)
        print(f"Loaded source words for {len(source_words)} characters")
    else:
        print("Warning: source_words.json not found. Run first_character.py to generate it.")
    
    # Load English words
    english_words = load_english_words(use_common_short=not args.all_words)
    if not english_words:
        print("Failed to load English words dictionary")
        return
    
    # Find words based on mode
    print(f"\nSearching for English words ({args.min_length}+ letters) in {args.mode.upper()} mode...")
    
    if args.mode == 'greedy':
        found = find_words_greedy(sequence, english_words, 
                                   min_length=args.min_length, max_length=args.max_length)
    else:
        found = find_words_overlapping(sequence, english_words,
                                        min_length=args.min_length, max_length=args.max_length)
    
    print(f"\nFound {len(found)} English words!\n")
    
    # Write results to file
    output_file = os.path.join(output_dir, f"found_words_{args.mode}.txt")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"English Words Found in Acrostic Sequence\n")
        f.write(f"{'='*70}\n\n")
        f.write(f"Mode: {args.mode.upper()}\n")
        f.write(f"Min length: {args.min_length}, Max length: {args.max_length}\n")
        f.write(f"Total words found: {len(found)}\n\n")
        
        if page_map and source_words:
            f.write(f"Words in order of appearance (with PDF page numbers and source words):\n")
            f.write(f"{'-'*70}\n\n")
            
            for position, word in found:
                # Get page numbers and source words for each letter
                word_len = len(word)
                if position + word_len <= len(page_map):
                    letter_pages = page_map[position:position + word_len]
                    words_used = source_words[position:position + word_len]
                    start_page = letter_pages[0]
                    end_page = letter_pages[-1]
                    
                    if start_page == end_page:
                        page_str = f"p.{start_page}"
                    else:
                        page_str = f"p.{start_page}-{end_page}"
                    
                    f.write(f"{word.upper()}\n")
                    f.write(f"  Position: {position}\n")
                    f.write(f"     Pages: {page_str}\n")
                    f.write(f"    Source: {' | '.join(words_used)}\n\n")
                else:
                    f.write(f"{word.upper()}\n")
                    f.write(f"  Position: {position}\n")
                    f.write(f"     Pages: N/A\n\n")
        elif page_map:
            f.write(f"Words in order of appearance (with PDF page numbers):\n")
            f.write(f"{'-'*70}\n\n")
            f.write(f"{'Position':>10}  {'Word':<15}  {'Pages':<20}  Letters from pages\n")
            f.write(f"{'-'*70}\n")
            
            for position, word in found:
                word_len = len(word)
                if position + word_len <= len(page_map):
                    letter_pages = page_map[position:position + word_len]
                    start_page = letter_pages[0]
                    end_page = letter_pages[-1]
                    
                    if start_page == end_page:
                        page_str = f"p.{start_page}"
                    else:
                        page_str = f"p.{start_page}-{end_page}"
                    
                    letter_detail = ", ".join([f"{word[i]}(p{letter_pages[i]})" for i in range(word_len)])
                    f.write(f"{position:>10}  {word:<15}  {page_str:<20}  {letter_detail}\n")
                else:
                    f.write(f"{position:>10}  {word:<15}  {'N/A':<20}\n")
        else:
            f.write(f"Words in order of appearance:\n")
            f.write(f"{'-'*70}\n\n")
            for position, word in found:
                f.write(f"Position {position:6d}: {word}\n")
        
        f.write(f"\n{'-'*70}\n")
        f.write(f"\nJust the words (in order):\n\n")
        words_only = [word for _, word in found]
        f.write(" ".join(words_only))
        f.write("\n")
        
        # For overlapping mode, show positions with multiple words
        if args.mode == 'overlapping':
            f.write(f"\n{'='*70}\n")
            f.write(f"\nPositions with multiple overlapping words:\n")
            f.write(f"{'-'*70}\n\n")
            
            # Group words by position
            from collections import defaultdict
            pos_words = defaultdict(list)
            for pos, word in found:
                pos_words[pos].append(word)
            
            # Show positions with 2+ words
            multi_positions = [(pos, words) for pos, words in sorted(pos_words.items()) if len(words) > 1]
            for pos, words in multi_positions[:100]:  # Show first 100
                if page_map and pos < len(page_map):
                    f.write(f"Position {pos:6d} (p.{page_map[pos]}): {', '.join(words)}\n")
                else:
                    f.write(f"Position {pos:6d}: {', '.join(words)}\n")
            
            if len(multi_positions) > 100:
                f.write(f"\n... and {len(multi_positions) - 100} more positions with multiple words\n")
    
    print(f"Results saved to: {output_file}")
    
    # Also copy to found_words.txt for compatibility
    import shutil
    found_words_path = os.path.join(output_dir, 'found_words.txt')
    shutil.copy(output_file, found_words_path)
    print(f"Also copied to: {found_words_path}")
    
    # Print first 20 words as preview with page info
    print(f"\nFirst 20 words found ({args.mode} mode):")
    for i, (pos, word) in enumerate(found[:20]):
        if page_map and pos + len(word) <= len(page_map):
            pages = page_map[pos:pos + len(word)]
            print(f"  {word} (p.{pages[0]}-{pages[-1]})" if pages[0] != pages[-1] else f"  {word} (p.{pages[0]})")
        else:
            print(f"  {word}")
    print("...")

if __name__ == "__main__":
    main()
