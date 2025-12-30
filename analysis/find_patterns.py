import fitz  # PyMuPDF
import re
from collections import Counter, defaultdict


def extract_capitals_from_pdf(pdf_path):
    """Extract all capital letters from a PDF file."""
    doc = fitz.open(pdf_path)
    capitals = []
    
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text")
        for char in text:
            if char.isupper() and char.isalpha():
                capitals.append(char)
    
    doc.close()
    return "".join(capitals)


def find_repeating_sequences(sequence, min_length=3, min_occurrences=3):
    """Find sequences that repeat multiple times."""
    results = {}
    seq_len = len(sequence)
    
    for length in range(min_length, min(20, seq_len // 2)):
        for i in range(seq_len - length):
            subseq = sequence[i:i+length]
            if subseq not in results:
                count = sequence.count(subseq)
                if count >= min_occurrences:
                    # Find all positions
                    positions = []
                    start = 0
                    while True:
                        pos = sequence.find(subseq, start)
                        if pos == -1:
                            break
                        positions.append(pos)
                        start = pos + 1
                    results[subseq] = {'count': count, 'positions': positions[:10]}  # Limit positions shown
    
    # Sort by length * count (significance)
    sorted_results = sorted(results.items(), key=lambda x: len(x[0]) * x[1]['count'], reverse=True)
    return sorted_results[:50]


def find_letter_runs(sequence, min_run=5):
    """Find runs of the same letter (e.g., XXXXX)."""
    runs = []
    i = 0
    while i < len(sequence):
        char = sequence[i]
        run_length = 1
        while i + run_length < len(sequence) and sequence[i + run_length] == char:
            run_length += 1
        if run_length >= min_run:
            runs.append((i, char, run_length))
        i += run_length
    return runs


def analyze_nth_letter(sequence, n, offset=0):
    """Extract every Nth letter starting from offset."""
    result = ""
    for i in range(offset, len(sequence), n):
        result += sequence[i]
    return result


def find_unusual_sections(sequence, window_size=100, threshold=0.5):
    """Find sections with unusual letter distributions (e.g., high concentration of one letter)."""
    unusual = []
    for i in range(0, len(sequence) - window_size, window_size // 2):
        window = sequence[i:i+window_size]
        counter = Counter(window)
        most_common_char, most_common_count = counter.most_common(1)[0]
        ratio = most_common_count / window_size
        if ratio >= threshold:
            unusual.append({
                'position': i,
                'dominant_char': most_common_char,
                'ratio': ratio,
                'sample': window[:50] + "..."
            })
    return unusual


def find_potential_words_at_intervals(sequence, english_words, intervals=[2, 3, 5, 7, 10]):
    """Look for words hidden at regular intervals."""
    results = {}
    for interval in intervals:
        for offset in range(interval):
            extracted = analyze_nth_letter(sequence, interval, offset)
            # Look for common words in extracted sequence
            found = []
            for word_len in range(4, 10):
                for i in range(min(1000, len(extracted) - word_len)):
                    candidate = extracted[i:i+word_len].lower()
                    if candidate in english_words:
                        found.append((i * interval + offset, candidate))
            if found:
                key = f"every_{interval}_offset_{offset}"
                results[key] = found[:20]  # Limit results
    return results


def letter_frequency_analysis(sequence):
    """Analyze letter frequency compared to typical English."""
    # Typical English letter frequencies (approximate)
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
        actual = (counter.get(letter, 0) / total) * 100
        expected = english_freq.get(letter, 0.5)
        deviation = actual - expected
        deviations.append((letter, actual, expected, deviation))
    
    # Sort by absolute deviation
    deviations.sort(key=lambda x: abs(x[3]), reverse=True)
    return deviations


def find_clusters(sequence, target_letters, window_size=50, threshold=0.3):
    """Find sections where specific letters are clustered."""
    clusters = []
    for i in range(0, len(sequence) - window_size, 10):
        window = sequence[i:i+window_size]
        target_count = sum(1 for c in window if c in target_letters)
        ratio = target_count / window_size
        if ratio >= threshold:
            clusters.append({
                'position': i,
                'ratio': ratio,
                'sample': window
            })
    return clusters


def main():
    pdf_path = "HOL_OCR.pdf"
    output_file = "pattern_analysis.txt"
    
    print("Extracting capitals from PDF...")
    sequence = extract_capitals_from_pdf(pdf_path)
    print(f"Total capitals: {len(sequence)}")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("PATTERN ANALYSIS - House of Leaves Capital Letters\n")
        f.write("=" * 70 + "\n\n")
        
        # 1. Letter Frequency Analysis
        f.write("-" * 70 + "\n")
        f.write("1. LETTER FREQUENCY DEVIATION FROM TYPICAL ENGLISH\n")
        f.write("-" * 70 + "\n")
        f.write("(Positive = more than expected, Negative = less than expected)\n\n")
        
        deviations = letter_frequency_analysis(sequence)
        f.write(f"{'Letter':<8} {'Actual%':<10} {'Expected%':<12} {'Deviation':<10}\n")
        f.write("-" * 45 + "\n")
        for letter, actual, expected, dev in deviations:
            f.write(f"{letter:<8} {actual:>6.2f}%    {expected:>6.2f}%      {dev:>+6.2f}%\n")
        
        # 2. Single Letter Runs
        f.write("\n" + "-" * 70 + "\n")
        f.write("2. SINGLE LETTER RUNS (5+ consecutive same letters)\n")
        f.write("-" * 70 + "\n\n")
        
        runs = find_letter_runs(sequence, min_run=5)
        if runs:
            for pos, char, length in runs[:30]:
                context_start = max(0, pos - 10)
                context_end = min(len(sequence), pos + length + 10)
                context = sequence[context_start:context_end]
                f.write(f"Position {pos:>6}: '{char}' x {length} times\n")
                f.write(f"  Context: ...{context}...\n\n")
        else:
            f.write("No significant runs found.\n")
        
        # 3. Repeating Sequences
        f.write("\n" + "-" * 70 + "\n")
        f.write("3. REPEATING SEQUENCES (3+ chars, appearing 3+ times)\n")
        f.write("-" * 70 + "\n\n")
        
        print("Finding repeating sequences (this may take a moment)...")
        repeats = find_repeating_sequences(sequence, min_length=3, min_occurrences=5)
        for subseq, data in repeats[:30]:
            f.write(f"'{subseq}' appears {data['count']} times\n")
            f.write(f"  First positions: {data['positions'][:5]}\n\n")
        
        # 4. Unusual Sections (high concentration of single letters)
        f.write("\n" + "-" * 70 + "\n")
        f.write("4. UNUSUAL SECTIONS (50%+ same letter in 100-char window)\n")
        f.write("-" * 70 + "\n\n")
        
        unusual = find_unusual_sections(sequence, window_size=100, threshold=0.5)
        for section in unusual[:20]:
            f.write(f"Position {section['position']}: {section['ratio']*100:.1f}% '{section['dominant_char']}'\n")
            f.write(f"  Sample: {section['sample']}\n\n")
        
        # 5. X-cluster analysis (seems significant from earlier data)
        f.write("\n" + "-" * 70 + "\n")
        f.write("5. X-HEAVY SECTIONS (X appears unusually often)\n")
        f.write("-" * 70 + "\n\n")
        
        x_clusters = find_clusters(sequence, 'X', window_size=50, threshold=0.3)
        f.write(f"Found {len(x_clusters)} X-heavy sections\n\n")
        for i, cluster in enumerate(x_clusters[:10]):
            f.write(f"Section {i+1} at position {cluster['position']}: {cluster['ratio']*100:.1f}% X\n")
            f.write(f"  {cluster['sample']}\n\n")
        
        # 6. Every Nth letter extraction (for hidden messages)
        f.write("\n" + "-" * 70 + "\n")
        f.write("6. EVERY NTH LETTER PATTERNS\n")
        f.write("-" * 70 + "\n\n")
        
        for n in [2, 3, 5, 7, 10, 13]:
            for offset in range(min(n, 3)):  # Check first few offsets
                extracted = analyze_nth_letter(sequence, n, offset)
                # Show first 200 chars
                f.write(f"Every {n}th letter (offset {offset}), first 200 chars:\n")
                f.write(f"  {extracted[:200]}\n\n")
        
        # 7. Specific interesting sequences to highlight
        f.write("\n" + "-" * 70 + "\n")
        f.write("7. NOTABLE SPECIFIC SEQUENCES FOUND\n")
        f.write("-" * 70 + "\n\n")
        
        # Look for specific patterns
        interesting_patterns = [
            'DNE', 'TFHMH', 'TNR', 'CLICK', 'HOLLOW', 'HOUSE', 
            'MARK', 'JOHNNY', 'TRUANT', 'NAVIDSON', 'ZAMPANO'
        ]
        
        for pattern in interesting_patterns:
            count = sequence.count(pattern)
            if count > 0:
                # Find first few positions
                positions = []
                start = 0
                while len(positions) < 5:
                    pos = sequence.find(pattern, start)
                    if pos == -1:
                        break
                    positions.append(pos)
                    start = pos + 1
                f.write(f"'{pattern}' appears {count} times at positions: {positions}\n")
        
        # 8. Look for word-like sequences that could be intentional
        f.write("\n" + "-" * 70 + "\n")
        f.write("8. POTENTIAL INTENTIONAL WORD SEQUENCES\n")
        f.write("-" * 70 + "\n\n")
        
        # Find sequences that look like intentional words (surrounded by random-looking text)
        word_patterns = [
            r'[^A-Z]([A-Z]{4,12})[^A-Z]',  # Isolated words
        ]
        
        # Look for readable words manually in key sections
        keywords_found = []
        for match in re.finditer(r'SUICIDE|CONSIDERING|ESCAPE|HOLLOW|CLICK|FUCK|BULL|SHIT|INTERVIEW|DIRECTOR|EXPOSURE|VALUABLE', sequence):
            keywords_found.append((match.start(), match.group()))
        
        if keywords_found:
            f.write("Potentially significant words found:\n")
            for pos, word in keywords_found:
                context_start = max(0, pos - 20)
                context_end = min(len(sequence), pos + len(word) + 20)
                context = sequence[context_start:context_end]
                f.write(f"  Position {pos}: {word}\n")
                f.write(f"    Context: ...{context}...\n\n")
    
    print(f"\nPattern analysis saved to: {output_file}")
    print("\n" + "=" * 50)
    print("QUICK SUMMARY OF INTERESTING FINDS:")
    print("=" * 50)
    
    # Print some highlights
    runs = find_letter_runs(sequence, min_run=10)
    if runs:
        print(f"\n• Found {len(runs)} long letter runs (10+ same letter)")
        for pos, char, length in runs[:3]:
            print(f"  - '{char}' repeated {length} times at position {pos}")
    
    unusual = find_unusual_sections(sequence, window_size=100, threshold=0.6)
    if unusual:
        print(f"\n• Found {len(unusual)} highly unusual sections (60%+ single letter)")
    
    # Count X sections
    x_count = sequence.count('X')
    print(f"\n• Letter 'X' appears {x_count} times ({x_count/len(sequence)*100:.2f}% of all capitals)")
    
    print(f"\nSee {output_file} for complete analysis!")


if __name__ == "__main__":
    main()

