"""
Analyze page 633 from House of Leaves for hidden patterns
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

# Add "safe" as the final word
final_word = "safe"

print("=" * 70)
print("PAGE 633 PATTERN ANALYSIS")
print("=" * 70)

# 1. First letter of each LINE
print("\n1. FIRST LETTER OF EACH LINE:")
first_letters_lines = ''.join(line[0] for line in lines)
print(f"   {first_letters_lines}")
print(f"   + '{final_word}'")

# 2. First letter of each WORD (all words)
print("\n2. FIRST LETTER OF EACH WORD:")
all_words = []
for line in lines:
    words = line.replace("'", " ").replace("à", "a").split()
    all_words.extend(words)
all_words.append(final_word)

first_letters_words = ''.join(w[0].lower() for w in all_words if w)
print(f"   {first_letters_words}")

# 3. Last letter of each LINE
print("\n3. LAST LETTER OF EACH LINE:")
last_letters_lines = ''.join(line.rstrip().rstrip('.').rstrip()[-1] for line in lines)
print(f"   {last_letters_lines}")

# 4. Last letter of each WORD
print("\n4. LAST LETTER OF EACH WORD:")
last_letters_words = ''.join(w.rstrip('.,;:')[-1].lower() for w in all_words if w)
print(f"   {last_letters_words}")

# 5. First letter of first word on each line (acrostic)
print("\n5. ACROSTIC (first word, first letter per line):")
acrostic = ''.join(line.split()[0][0] for line in lines)
print(f"   {acrostic} + s(afe)")

# 6. Look for words spelled out in first letters
print("\n6. SEARCHING FOR HIDDEN WORDS IN FIRST-LETTER SEQUENCES:")
# Check various reading methods
sequences_to_check = [
    ("Lines down", first_letters_lines.lower()),
    ("Words across", first_letters_words),
    ("Lines reversed", first_letters_lines.lower()[::-1]),
    ("Words reversed", first_letters_words[::-1]),
]

# Common words to look for
search_words = ['love', 'fear', 'safe', 'help', 'lost', 'dark', 'home', 'find', 
                'hide', 'seek', 'door', 'wall', 'maze', 'echo', 'void', 'fall',
                'run', 'stay', 'here', 'gone', 'wait', 'time', 'real', 'true',
                'lies', 'hope', 'dead', 'live', 'path', 'mark', 'will', 'save',
                'trap', 'free', 'open', 'shut', 'burn', 'cold', 'warm', 'paris']

for name, seq in sequences_to_check:
    print(f"\n   {name}: {seq[:80]}...")
    found = []
    for word in search_words:
        if word in seq:
            idx = seq.index(word)
            found.append(f"'{word}' at position {idx}")
    if found:
        for f in found:
            print(f"      FOUND: {f}")

# 7. Every Nth letter patterns
print("\n7. EVERY Nth LETTER PATTERNS:")
for n in [2, 3, 5, 7]:
    for offset in range(n):
        pattern = first_letters_words[offset::n]
        if len(pattern) >= 5:
            # Check for words
            for word in search_words:
                if word in pattern.lower():
                    print(f"   Every {n}th (offset {offset}): ...{word}... found!")
                    print(f"   Full pattern: {pattern[:50]}")

# 8. Diagonal reading (treating as grid)
print("\n8. SPECIAL PATTERNS:")
# Check if reading certain positions spells something
print("   First letters of lines 10-14: ", end="")
print(''.join(lines[i].split()[0][0] for i in range(9, 14)))  # r e s p l

# 9. Word count analysis
print("\n9. WORD COUNT PER LINE:")
for i, line in enumerate(lines[:10], 1):
    words = line.split()
    print(f"   Line {i:2d}: {len(words)} words - first letters: {''.join(w[0] for w in words)}")

# 10. Capital letters only
print("\n10. CAPITAL LETTERS ONLY:")
capitals = ''.join(c for line in lines for c in line if c.isupper())
print(f"    {capitals}")

# 11. Check for "MRES" pattern (house of leaves reference)
print("\n11. NOTABLE SEQUENCES:")
# First letter of first word each line, grouped
grouped = [first_letters_lines[i:i+5] for i in range(0, len(first_letters_lines), 5)]
for i, g in enumerate(grouped):
    print(f"    Group {i+1}: {g}")

print("\n" + "=" * 70)
print("PARIS LOCATIONS IDENTIFIED:")
print("=" * 70)
paris_locations = [
    "cardinal lemoine (Metro, 5th)",
    "porte dauphine (Metro, 16th)", 
    "rue des belles feuilles (Street, 16th)",
    "place de la concorde (Square, 8th)",
    "gare (Station)",
    "montparnasse (District/Station)",
    "pompidou (Centre Pompidou)",
    "la contrescarpe (Place, 5th)",
    "quai des célestins (Riverbank, 4th)",
    "Pigalle (District, 18th)",
    "jardin du luxembourg (Gardens, 6th)"
]
for loc in paris_locations:
    print(f"  • {loc}")

print("\n" + "=" * 70)
print("INTERPRETATION:")
print("=" * 70)
print("""
The page appears to be a CONCRETE POEM describing a journey through Paris,
with the text forming a downward-pointing FUNNEL shape - perhaps representing:
  - Descending into the labyrinth (a key theme in House of Leaves)
  - The narrowing of consciousness/perspective
  - A spiral downward into the unknown

The word 'safe' at the bottom could indicate:
  - Finding safety at the end of the journey
  - A destination or refuge
  - An ironic statement (nothing is truly 'safe' in the novel)

The locations trace a rough path across Paris, possibly meaningful to 
the narrative or a character's journey.
""")

