import fitz  # PyMuPDF
import re
from collections import Counter


def load_common_words():
    """
    Load common English words only - no obscure dictionary words.
    Uses Google's 10,000 most common English words list.
    """
    print("Loading common English words...")
    try:
        import urllib.request
        # Google's 10,000 most common English words
        url = "https://raw.githubusercontent.com/first20hours/google-10000-english/master/google-10000-english.txt"
        response = urllib.request.urlopen(url)
        words_text = response.read().decode('utf-8')
        word_set = set(w.strip().lower() for w in words_text.strip().split('\n') if w.strip() and len(w.strip()) >= 3)
        
        # Also add a secondary list for more coverage of common words
        url2 = "https://raw.githubusercontent.com/first20hours/google-10000-english/master/google-10000-english-usa.txt"
        try:
            response2 = urllib.request.urlopen(url2)
            words_text2 = response2.read().decode('utf-8')
            word_set.update(w.strip().lower() for w in words_text2.strip().split('\n') if w.strip() and len(w.strip()) >= 3)
        except:
            pass
        
        # Filter out very short words and single letters that aren't real words
        word_set = {w for w in word_set if len(w) >= 3}
        
        # Remove some common false positives (abbreviations, non-words)
        false_positives = {
            'www', 'http', 'html', 'com', 'org', 'net', 'edu', 'gov',
            'pdf', 'jpg', 'gif', 'png', 'exe', 'dll', 'sys', 'txt',
            'inc', 'ltd', 'llc', 'plc', 'etc', 'iii', 'iiii', 'viii'
        }
        word_set -= false_positives
        
        print(f"Loaded {len(word_set)} common English words")
        return word_set
        
    except Exception as e:
        print(f"Error loading common words: {e}")
        # Fallback to a basic common words set
        return load_fallback_common_words()


def load_fallback_common_words():
    """Fallback set of very common English words."""
    # This is a curated list of common conversational words
    common = {
        # Common verbs
        'have', 'has', 'had', 'do', 'does', 'did', 'done', 'make', 'made', 'say', 'said',
        'go', 'goes', 'went', 'gone', 'take', 'took', 'taken', 'come', 'came', 'see', 'saw',
        'seen', 'know', 'knew', 'known', 'get', 'got', 'give', 'gave', 'given', 'find', 'found',
        'think', 'thought', 'tell', 'told', 'become', 'became', 'leave', 'left', 'put', 'keep',
        'kept', 'let', 'begin', 'began', 'seem', 'help', 'show', 'showed', 'shown', 'hear',
        'heard', 'play', 'run', 'ran', 'move', 'live', 'believe', 'hold', 'held', 'bring',
        'brought', 'happen', 'write', 'wrote', 'written', 'provide', 'sit', 'sat', 'stand',
        'stood', 'lose', 'lost', 'pay', 'paid', 'meet', 'met', 'include', 'continue', 'set',
        'learn', 'change', 'lead', 'led', 'understand', 'understood', 'watch', 'follow',
        'stop', 'create', 'speak', 'spoke', 'spoken', 'read', 'allow', 'add', 'spend', 'spent',
        'grow', 'grew', 'grown', 'open', 'walk', 'win', 'won', 'offer', 'remember', 'love',
        'consider', 'appear', 'buy', 'bought', 'wait', 'serve', 'die', 'died', 'send', 'sent',
        'expect', 'build', 'built', 'stay', 'fall', 'fell', 'fallen', 'cut', 'reach', 'kill',
        'remain', 'suggest', 'raise', 'pass', 'sell', 'sold', 'require', 'report', 'decide',
        'pull', 'escape', 'click', 'fuck', 'shit', 'damn', 'hell',
        # Common nouns
        'time', 'year', 'people', 'way', 'day', 'man', 'men', 'woman', 'women', 'child',
        'children', 'world', 'life', 'hand', 'part', 'place', 'case', 'week', 'company',
        'system', 'program', 'question', 'work', 'government', 'number', 'night', 'point',
        'home', 'water', 'room', 'mother', 'area', 'money', 'story', 'fact', 'month', 'lot',
        'right', 'study', 'book', 'eye', 'job', 'word', 'business', 'issue', 'side', 'kind',
        'head', 'house', 'service', 'friend', 'father', 'power', 'hour', 'game', 'line',
        'end', 'member', 'law', 'car', 'city', 'community', 'name', 'president', 'team',
        'minute', 'idea', 'kid', 'body', 'information', 'back', 'parent', 'face', 'others',
        'level', 'office', 'door', 'health', 'person', 'art', 'war', 'history', 'party',
        'result', 'change', 'morning', 'reason', 'research', 'girl', 'guy', 'moment', 'air',
        'teacher', 'force', 'education', 'death', 'fear', 'love', 'hate', 'pain', 'hope',
        'suicide', 'murder', 'director', 'interview', 'exposure', 'hollow', 'dark', 'darkness',
        'monster', 'echo', 'labyrinth', 'minotaur', 'escape', 'trapped', 'alone', 'lost',
        'secret', 'hidden', 'message', 'code', 'truth', 'lies', 'help', 'save',
        # Common adjectives
        'good', 'new', 'first', 'last', 'long', 'great', 'little', 'own', 'other', 'old',
        'right', 'big', 'high', 'different', 'small', 'large', 'next', 'early', 'young',
        'important', 'few', 'public', 'bad', 'same', 'able', 'dark', 'black', 'white',
        'dead', 'alive', 'real', 'fake', 'true', 'false', 'empty', 'full', 'open', 'closed',
        # Common adverbs
        'just', 'also', 'very', 'often', 'however', 'too', 'usually', 'really', 'early',
        'never', 'always', 'sometimes', 'together', 'likely', 'simply', 'generally', 'instead',
        'actually', 'finally', 'maybe', 'perhaps', 'probably',
        # Other common words
        'the', 'and', 'that', 'this', 'with', 'for', 'are', 'but', 'not', 'you', 'all',
        'can', 'her', 'was', 'one', 'our', 'out', 'they', 'been', 'have', 'from',
        'about', 'into', 'than', 'them', 'then', 'now', 'look', 'only', 'its', 'over',
        'such', 'your', 'after', 'most', 'also', 'made', 'should', 'where', 'through',
        'being', 'those', 'both', 'between', 'well', 'very', 'under', 'still', 'these',
        # Names that might be relevant
        'johnny', 'truant', 'mark', 'will', 'tom', 'john', 'karen', 'billy', 'chad',
        'navidson', 'zampano', 'holloway'
    }
    print(f"Using fallback common words list: {len(common)} words")
    return common


def extract_mid_sentence_capitals(pdf_path):
    """Extract capital letters that appear MID-SENTENCE only."""
    doc = fitz.open(pdf_path)
    capitals = []
    
    print(f"--- Extracting MID-SENTENCE capitals from: {pdf_path} ---")
    
    total_caps = 0
    filtered_count = 0
    
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text")
        
        i = 0
        while i < len(text):
            char = text[i]
            
            if char.isupper() and char.isalpha():
                total_caps += 1
                
                # Check if this capital starts a sentence or line
                is_start = False
                
                j = i - 1
                found_context = False
                
                while j >= 0 and not found_context:
                    prev_char = text[j]
                    
                    if prev_char in ' \t':
                        j -= 1
                        continue
                    
                    if prev_char in '.!?\n:;':
                        is_start = True
                        found_context = True
                    elif prev_char in '"\'([':
                        j -= 1
                        continue
                    else:
                        found_context = True
                
                if j < 0:
                    is_start = True
                
                if is_start:
                    filtered_count += 1
                else:
                    capitals.append((char, page_num))
            
            i += 1
        
        if page_num % 100 == 0:
            print(f"  Processed page {page_num}...")
    
    doc.close()
    
    print(f"\n  Total capitals: {total_caps}")
    print(f"  Filtered (sentence/line starts): {filtered_count}")
    print(f"  Remaining mid-sentence: {len(capitals)}")
    
    return capitals


def find_words_greedy(capitals, common_words, min_length=4, max_length=15):
    """
    Greedy word finding - find longest word at each position, no overlaps.
    Only uses common conversational English words.
    """
    sequence = "".join(char for char, _ in capitals)
    sequence_lower = sequence.lower()
    found_words = []
    
    i = 0
    while i < len(sequence_lower):
        best_word = None
        best_length = 0
        
        # Try to find the longest word starting at position i
        for length in range(max_length, min_length - 1, -1):  # Start from longest
            if i + length > len(sequence_lower):
                continue
            candidate = sequence_lower[i:i+length]
            if candidate in common_words:
                best_word = candidate
                best_length = length
                break  # Found longest, stop looking
        
        if best_word:
            page = capitals[i][1] if i < len(capitals) else -1
            found_words.append((i, best_word, page))
            i += best_length  # Skip past this word (greedy)
        else:
            i += 1
    
    return found_words


def find_specific_patterns(capitals):
    """Find specific interesting patterns."""
    sequence = "".join(char for char, _ in capitals)
    patterns_found = []
    
    # Patterns we specifically want to find
    patterns = [
        'CLICKCLICKCLICK', 'CLICK',
        'BULLSHIT', 'FUCKYOU', 'FUCK', 'SHIT',
        'CONSIDERINGSUICIDE', 'CONSIDERING', 'SUICIDE',
        'HOLLOWAY', 'HOLLOW',
        'ESCAPE', 'VALUABLES', 'VALUABLE',
        'POSTEXPOSUREEFFECTSRATING', 'EXPOSURE',
        'ENDOFINTERVIEW', 'INTERVIEW',
        'NEWDIRECTOR', 'DIRECTOR',
        'JOHNNYTRUANT', 'JOHNNYISTRUANT', 'JOHNNY', 'TRUANT',
        'HOUSE', 'MARK', 'ZAMPANO', 'NAVIDSON',
        'MINOTAUR', 'LABYRINTH', 'DARKNESS', 'ECHO',
        'MONSTER', 'FEAR', 'DEATH', 'LOST', 'ALONE',
        'HELP', 'SAVE', 'TRAPPED', 'SECRET', 'HIDDEN',
        'LOVE', 'HATE', 'PAIN', 'HOPE', 'TRUTH',
        'MURDER', 'KILL', 'DEAD', 'DYING', 'DIE'
    ]
    
    for pattern in patterns:
        start = 0
        while True:
            pos = sequence.find(pattern, start)
            if pos == -1:
                break
            page = capitals[pos][1] if pos < len(capitals) else -1
            patterns_found.append((pattern, pos, page))
            start = pos + 1
    
    return patterns_found


def main():
    pdf_path = "HOL_OCR.pdf"
    output_file = "capitals_common_words.txt"
    
    # Extract mid-sentence capitals
    print("Extracting mid-sentence capitals...")
    capitals = extract_mid_sentence_capitals(pdf_path)
    sequence = "".join(char for char, _ in capitals)
    
    # Load common words only
    common_words = load_common_words()
    
    # Find words (greedy, common words only)
    print("\nFinding common English words (greedy matching)...")
    found_words = find_words_greedy(capitals, common_words, min_length=4)
    
    # Find specific patterns
    print("Finding specific patterns...")
    patterns = find_specific_patterns(capitals)
    
    # Count significant words (5+ letters)
    significant_words = [(pos, word, page) for pos, word, page in found_words if len(word) >= 5]
    
    print(f"\nFound {len(found_words)} common words (greedy)")
    print(f"Found {len(significant_words)} significant words (5+ letters)")
    print(f"Found {len(patterns)} specific pattern matches")
    
    # Write results
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("CAPITAL LETTERS ANALYSIS - COMMON WORDS ONLY (GREEDY)\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"Source: {pdf_path}\n")
        f.write(f"Mid-sentence capitals: {len(capitals)}\n")
        f.write(f"Common words found: {len(found_words)}\n")
        f.write(f"Significant words (5+ letters): {len(significant_words)}\n\n")
        
        # Specific patterns found
        f.write("=" * 70 + "\n")
        f.write("SPECIFIC PATTERNS FOUND (with page numbers)\n")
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
                context_start = max(0, pos - 12)
                context_end = min(len(sequence), pos + len(pattern) + 12)
                context = sequence[context_start:context_end]
                f.write(f"  PAGE {page:>4}, Pos {pos:>6}: ...{context}...\n")
        
        # Significant common words
        f.write("\n" + "=" * 70 + "\n")
        f.write("SIGNIFICANT COMMON WORDS FOUND (5+ letters)\n")
        f.write("=" * 70 + "\n\n")
        
        # Sort by length then alphabetically
        sig_sorted = sorted(significant_words, key=lambda x: (-len(x[1]), x[1]))
        
        for pos, word, page in sig_sorted:
            context_start = max(0, pos - 8)
            context_end = min(len(sequence), pos + len(word) + 8)
            context = sequence[context_start:context_end]
            f.write(f"PAGE {page:>4}: '{word}' ({len(word)} letters)\n")
            f.write(f"         ...{context}...\n\n")
        
        # All words by page
        f.write("\n" + "=" * 70 + "\n")
        f.write("ALL COMMON WORDS BY PAGE (Greedy)\n")
        f.write("=" * 70 + "\n\n")
        
        words_by_page = {}
        for pos, word, page in found_words:
            if page not in words_by_page:
                words_by_page[page] = []
            words_by_page[page].append(word)
        
        for page in sorted(words_by_page.keys()):
            words = words_by_page[page]
            if len(words) > 0:
                f.write(f"Page {page:>4}: {' '.join(words)}\n")
        
        # Words as continuous text
        f.write("\n" + "=" * 70 + "\n")
        f.write("ALL WORDS AS CONTINUOUS TEXT\n")
        f.write("=" * 70 + "\n\n")
        
        all_words = [word for _, word, _ in found_words]
        f.write(" ".join(all_words))
        f.write("\n")
    
    print(f"\nResults saved to: {output_file}")
    
    # Print highlights
    print("\n" + "=" * 60)
    print("KEY FINDINGS (Common words only, greedy matching):")
    print("=" * 60)
    
    print("\nSpecific patterns found:")
    printed = set()
    for pattern, pos, page in sorted(patterns, key=lambda x: -len(x[0])):
        if pattern not in printed:
            print(f"  Page {page:>4}: {pattern}")
            printed.add(pattern)
    
    print(f"\nSignificant common words found: {len(significant_words)}")
    print("Top 20 by length:")
    for pos, word, page in sig_sorted[:20]:
        print(f"  Page {page:>4}: {word}")


if __name__ == "__main__":
    main()

