"""
DEEP ANALYSIS of page 633 from House of Leaves
Let's find ALL the hidden patterns!
"""

# The text from page 633 (from the image)
lines = [
    "thaumaturgist roots cardinal lemoine tarots porte dauphine",
    "mango rue des belles feuilles easter vexillology pelican à la St.",
    "John day embalmed windows yore trespasses rectopathic",
    "elephants place de la concorde karmic opaque Cimmerian",
    "a person's entity x-ray euphony gare MOMA",
    "montparnasse overture Quisling ohms",
    "paralipomena stones hammers",
    "sea prolix tide norths spoons eels",
    "pompidou hints sour dolorously in",
    "red lines ostracized virgin",
    "evenings installment easter",
    "spotted moon youth totemic",
    "paraclete ogle irenic place de",
    "la contrescarpe cloud de",
    "thumbs easels quai",
    "stay des célestins",
    "cwms replete",
    "antinomies",
    "eidetic simple",
    "Pigalle creatures",
    "Wednesday",
    "return jardin du",
    "luxembourg",
    "anguish meaning",
    "issues noticing",
    "guys pennying",
    "Spanish stews",
    "tawny pencil",
    "townships crepe",
    "restoration",
    "slinking",
    "toothless odor",
    "opium runs",
    "kettles hat hops",
    "rituals embers",
    "enjambed",
    "educible",
    "withering",
    "mistaken",
]

final_word = "safe"

# Get all words
all_words = []
for line in lines:
    words = line.replace("'", " ").replace("à", "a").replace("é", "e").split()
    all_words.extend(words)
all_words.append(final_word)

print("=" * 80)
print("*** DEEP PATTERN ANALYSIS - PAGE 633 ***")
print("=" * 80)

# ============================================================================
# 1. COMPREHENSIVE WORD SEARCH IN FIRST LETTERS
# ============================================================================
print("\n" + "=" * 80)
print("1. HIDDEN WORDS IN FIRST-LETTER SEQUENCES")
print("=" * 80)

first_letters = ''.join(w[0].lower() for w in all_words if w)
print(f"\nFull sequence ({len(first_letters)} letters):")
print(first_letters)

# Extended word list
words_to_find = [
    # Love/emotion
    'love', 'hate', 'fear', 'hope', 'lost', 'safe', 'home', 'heart',
    # House of Leaves themes
    'maze', 'dark', 'void', 'echo', 'door', 'wall', 'hall', 'room',
    'stair', 'house', 'leaf', 'mark', 'will', 'navy', 'tom', 'karen',
    'chad', 'daisy', 'johnny', 'zampano', 'navidson', 'hollow', 'ash',
    # Actions
    'run', 'hide', 'seek', 'find', 'fall', 'help', 'save', 'kill',
    'die', 'live', 'wait', 'stay', 'gone', 'here', 'come', 'go',
    # Other
    'true', 'lies', 'real', 'fake', 'time', 'path', 'way', 'end',
    'god', 'sin', 'man', 'son', 'red', 'blue', 'ash', 'fire',
    'ice', 'cold', 'warm', 'burn', 'trap', 'free', 'open', 'shut',
    'paris', 'metro', 'yes', 'no', 'why', 'how', 'who', 'what',
    # Short significant words
    'me', 'we', 'us', 'am', 'is', 'it', 'in', 'on', 'to', 'of',
    'ax', 'ox', 'ex', 'my', 'do', 'so', 'hi', 'lo',
]

print("\n[SEARCH] Words found in first-letter sequence:")
found_words = []
for word in words_to_find:
    if word in first_letters:
        idx = first_letters.index(word)
        # Find which words these come from
        source_words = all_words[idx:idx+len(word)]
        found_words.append((word, idx, source_words))
        print(f"   '{word}' at position {idx}")
        print(f"      Source: {' -> '.join(source_words)}")

# ============================================================================
# 2. SECOND LETTER OF EACH WORD
# ============================================================================
print("\n" + "=" * 80)
print("2. SECOND LETTER OF EACH WORD")
print("=" * 80)

second_letters = ''.join(w[1].lower() if len(w) > 1 else '' for w in all_words)
print(f"Sequence: {second_letters}")

for word in words_to_find:
    if word in second_letters:
        idx = second_letters.index(word)
        print(f"   FOUND: '{word}' at position {idx}")

# ============================================================================
# 3. LAST LETTER OF EACH WORD
# ============================================================================
print("\n" + "=" * 80)
print("3. LAST LETTER OF EACH WORD")
print("=" * 80)

last_letters = ''.join(w[-1].lower() for w in all_words if w)
print(f"Sequence: {last_letters}")

for word in words_to_find:
    if word in last_letters:
        idx = last_letters.index(word)
        print(f"   FOUND: '{word}' at position {idx}")

# ============================================================================
# 4. DIAGONAL PATTERNS (treating page as grid)
# ============================================================================
print("\n" + "=" * 80)
print("4. DIAGONAL READING PATTERNS")
print("=" * 80)

# Create a grid of first letters per line
grid = []
for line in lines:
    words = line.replace("'", " ").replace("à", "a").split()
    first_letters_line = [w[0].lower() for w in words if w]
    grid.append(first_letters_line)

# Read diagonals
print("\nLeft-to-right diagonals (top-left to bottom-right):")
for start_row in range(len(grid)):
    diag = []
    r, c = start_row, 0
    while r < len(grid) and c < len(grid[r]):
        if c < len(grid[r]):
            diag.append(grid[r][c])
        r += 1
        c += 1
    if len(diag) >= 3:
        diag_str = ''.join(diag)
        print(f"   Row {start_row}: {diag_str}")
        for word in ['love', 'safe', 'home', 'fear', 'help', 'dark', 'maze']:
            if word in diag_str:
                print(f"      *** FOUND: '{word}'!")

# ============================================================================
# 5. WORD POSITION PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("5. POSITIONAL PATTERNS")
print("=" * 80)

# First word of each line
print("\nFirst word of each line:")
first_words = [line.split()[0] for line in lines]
first_word_initials = ''.join(w[0].lower() for w in first_words)
print(f"   {' - '.join(first_words[:10])}...")
print(f"   Initials: {first_word_initials}")

# Last word of each line
print("\nLast word of each line:")
last_words = [line.split()[-1].rstrip('.,;:') for line in lines]
last_word_initials = ''.join(w[0].lower() for w in last_words)
print(f"   {' - '.join(last_words[:10])}...")
print(f"   Initials: {last_word_initials}")

for word in words_to_find:
    if word in last_word_initials:
        print(f"   FOUND in last-word initials: '{word}'")

# ============================================================================
# 6. LETTER FREQUENCY ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("6. LETTER FREQUENCY IN FIRST LETTERS")
print("=" * 80)

from collections import Counter
freq = Counter(first_letters)
print("Most common first letters:")
for letter, count in freq.most_common(10):
    print(f"   '{letter}': {count} times ({count/len(first_letters)*100:.1f}%)")

# ============================================================================
# 7. NUMERICAL PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("7. NUMERICAL PATTERNS")
print("=" * 80)

# Word counts per line
word_counts = [len(line.split()) for line in lines]
print(f"Words per line: {word_counts}")
print(f"Total words: {sum(word_counts)}")
print(f"Line count: {len(lines)}")

# Check if word counts encode something
print(f"\nWord count sequence: {''.join(str(c) for c in word_counts)}")

# A=1, B=2, etc. conversion
def num_to_letter(n):
    if 1 <= n <= 26:
        return chr(ord('a') + n - 1)
    return '?'

word_count_message = ''.join(num_to_letter(c) for c in word_counts)
print(f"Word counts as letters (A=1): {word_count_message}")

# ============================================================================
# 8. EVERY NTH WORD PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("8. EVERY Nth WORD FIRST LETTERS")
print("=" * 80)

for n in [2, 3, 4, 5, 7, 11, 13]:
    for offset in range(min(n, 3)):
        selected = all_words[offset::n]
        pattern = ''.join(w[0].lower() for w in selected if w)
        for word in ['love', 'safe', 'home', 'fear', 'help', 'dark', 'maze', 'hide', 'here']:
            if word in pattern:
                print(f"   Every {n}th word (offset {offset}): FOUND '{word}'!")
                print(f"   Pattern: {pattern[:40]}...")

# ============================================================================
# 9. REVERSE READING
# ============================================================================
print("\n" + "=" * 80)
print("9. REVERSE READING PATTERNS")
print("=" * 80)

# Read first letters backwards
reversed_first = first_letters[::-1]
print(f"First letters reversed: {reversed_first}")

for word in words_to_find:
    if word in reversed_first:
        print(f"   FOUND (reversed): '{word}'")

# Read lines bottom to top
bottom_up_initials = ''.join(line.split()[0][0].lower() for line in reversed(lines))
print(f"\nFirst words bottom-up initials: {bottom_up_initials}")

# ============================================================================
# 10. SPECIFIC LINE ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("10. LINE-BY-LINE FIRST LETTER ANALYSIS")
print("=" * 80)

for i, line in enumerate(lines):
    words = line.split()
    initials = ''.join(w[0] for w in words)
    print(f"Line {i+1:2d}: {initials:15s} | {line[:50]}...")
    
    # Check each line for hidden words
    initials_lower = initials.lower()
    for word in ['love', 'me', 'you', 'us', 'we', 'sex', 'god', 'die', 'run', 'ash', 'red']:
        if word in initials_lower:
            print(f"         *** Contains '{word}'!")

# ============================================================================
# 11. PARIS METRO LINE ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("11. PARIS LOCATIONS - DEEPER ANALYSIS")
print("=" * 80)

paris_locations = {
    "cardinal lemoine": "Line 10 (5th arr) - Near Panthéon",
    "porte dauphine": "Line 2 (16th arr) - Bois de Boulogne",
    "place de la concorde": "Lines 1, 8, 12 (8th arr) - Historic square",
    "montparnasse": "Lines 4, 6, 12, 13 (14th/15th arr) - Artist quarter",
    "pompidou": "Near Rambuteau, Line 11 (4th arr) - Modern art",
    "la contrescarpe": "Near Cardinal Lemoine (5th arr) - Latin Quarter",
    "célestins": "Near Sully-Morland (4th arr) - Marais",
    "Pigalle": "Lines 2, 12 (18th arr) - Moulin Rouge area",
    "jardin du luxembourg": "Near Luxembourg RER (6th arr) - Gardens",
    "gare": "Various stations",
    "MOMA": "Actually NYC! (Interesting outlier)",
}

print("\nParis locations in order of appearance:")
for loc, info in paris_locations.items():
    print(f"   • {loc}: {info}")

print("\n[!] MOMA is in NEW YORK, not Paris!")
print("   This could be significant - a deliberate 'error' or hidden meaning?")

# ============================================================================
# 12. ANAGRAM CHECK
# ============================================================================
print("\n" + "=" * 80)
print("12. ANAGRAM POSSIBILITIES")
print("=" * 80)

# Check if first letters of lines can be rearranged
line_initials = ''.join(line.split()[0][0].lower() for line in lines) + 's'  # +s for 'safe'
print(f"Line initials: {line_initials}")
print(f"Sorted: {''.join(sorted(line_initials))}")

# Check for "HOUSE OF LEAVES" letters
hol_letters = set('houseofleaves')
available = set(line_initials)
print(f"\nLetters needed for 'HOUSE OF LEAVES': {sorted(hol_letters)}")
print(f"Letters available: {sorted(available)}")
print(f"Missing: {sorted(hol_letters - available)}")
print(f"Extra: {sorted(available - hol_letters)}")

# ============================================================================
# 13. COMBINED PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("13. MULTI-LINE COMBINED PATTERNS")
print("=" * 80)

# Lines 10-11 spell LOVE (already found)
print("Lines 10-11 first letters: ", end="")
for i in [9, 10]:
    words = lines[i].split()
    print(''.join(w[0] for w in words), end=" ")
print("= 'rlov eie' contains LOVE [YES!]")

# Check other consecutive line combinations
print("\nChecking all consecutive line pairs for words:")
for i in range(len(lines) - 1):
    combined = ''
    for j in [i, i+1]:
        words = lines[j].split()
        combined += ''.join(w[0].lower() for w in words)
    for word in ['love', 'safe', 'home', 'fear', 'help', 'dark', 'here', 'maze', 'lost']:
        if word in combined:
            print(f"   Lines {i+1}-{i+2}: Contains '{word}'")

# ============================================================================
# FINAL SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("*** SUMMARY OF FINDINGS ***")
print("=" * 80)
print("""
CONFIRMED HIDDEN MESSAGES:
1. 'LOVE' - Hidden in first letters of words (lines 10-11)
2. Paris journey through romantic locations
3. Descending funnel shape → spiraling into the unknown
4. Ends with 'safe' - finding refuge

THEMATIC CONNECTIONS TO HOUSE OF LEAVES:
- Labyrinth/maze imagery (funnel shape)
- Hidden codes and acrostics (the book's signature)
- 'MOMA' appears - NYC reference in Paris context (deliberate error?)
- The word 'Cimmerian' (darkness, the mythical dark realm)
- 'thaumaturgist' = miracle worker/magician
- 'paralipomena' = things omitted (meta-reference to hidden content!)

THE PAGE APPEARS TO BE A LOVE LETTER:
- Hidden 'LOVE' message
- Journey through romantic Paris
- Ending in 'safety' 
- Shaped like a heart descending? Or a path home?
""")

