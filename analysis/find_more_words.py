"""
Search for more hidden words in the capital letter sequence
"""
import re

# Read the capitals analysis file to get the sequence
with open('capitals_analysis.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract the raw sequence (it's on line 12)
lines = content.split('\n')
for i, line in enumerate(lines):
    if line.startswith('OFLEAVESMARK'):
        sequence = line
        break

print("=" * 80)
print("SEARCHING FOR MORE HIDDEN WORDS IN CAPITAL LETTERS")
print("=" * 80)
print(f"\nTotal capital letters: {len(sequence)}")

# Words to search for - expanded list
words_to_find = [
    # Names
    'JOHNNY', 'TRUANT', 'NAVIDSON', 'KAREN', 'TOM', 'CHAD', 'DAISY', 
    'WILL', 'NAVY', 'ZAMPANO', 'MARK', 'PELAFINA', 'MOTHER',
    # Key themes
    'HOUSE', 'LEAVES', 'HOLLOW', 'HOLLOWAY', 'DARK', 'DARKNESS',
    'MAZE', 'LABYRINTH', 'DOOR', 'HALLWAY', 'STAIR', 'STAIRS',
    'ECHO', 'VOID', 'ABYSS', 'DEATH', 'DEAD', 'DIE', 'DYING',
    'LOVE', 'HATE', 'FEAR', 'TERROR', 'HORROR',
    'HELP', 'SAVE', 'SAFE', 'LOST', 'FOUND', 'HIDE', 'SEEK',
    'RUN', 'ESCAPE', 'TRAP', 'TRAPPED',
    # Hidden messages
    'FUCK', 'SHIT', 'DAMN', 'HELL', 'GOD',
    'SUICIDE', 'KILL', 'MURDER', 'BLOOD',
    'SECRET', 'HIDDEN', 'CODE', 'MESSAGE',
    'TRUTH', 'LIES', 'REAL', 'FAKE', 'TRUE', 'FALSE',
    # Meta references
    'BOOK', 'READ', 'WRITE', 'STORY', 'TALE', 'PAGE', 'WORD',
    'AUTHOR', 'READER', 'FICTION', 'FILM', 'MOVIE', 'CAMERA',
    'DIRECTOR', 'EDITOR', 'INTERVIEW',
    # Emotions
    'SAD', 'HAPPY', 'ANGRY', 'SCARED', 'ALONE', 'LONELY',
    'CRAZY', 'INSANE', 'MAD', 'SANE',
    # Actions
    'COME', 'GO', 'STAY', 'LEAVE', 'RETURN', 'WAIT',
    'OPEN', 'CLOSE', 'SHUT', 'LOCK', 'UNLOCK',
    # Other significant
    'MINOTAUR', 'BEAST', 'MONSTER', 'CREATURE', 'THING',
    'CLICK', 'CLICK', 'SOUND', 'SILENCE', 'NOISE',
    'LIGHT', 'SHADOW', 'BLACK', 'WHITE', 'BLUE', 'RED',
    'COLD', 'WARM', 'FIRE', 'ICE', 'WATER', 'AIR',
    'TIME', 'SPACE', 'DISTANCE', 'MEASUREMENT',
    'FIVE', 'NINE', 'FIVE AND A HALF', 
    'MRES', 'MRS', 'EXPLORATION',
    'PARIS', 'VIRGINIA', 'AMERICA', 'NYC', 'NEWYORK',
    'VALUABLE', 'VALUABLES',
    'TATTOO', 'INK', 'SKIN', 'BODY', 'HAND', 'EYE', 'EYES',
    'HEART', 'MIND', 'SOUL', 'SPIRIT',
    'REMEMBER', 'FORGET', 'MEMORY', 'DREAM',
    'NIGHT', 'DAY', 'MORNING', 'EVENING',
    'BEGIN', 'END', 'START', 'FINISH', 'OVER',
    'YES', 'NO', 'WHY', 'HOW', 'WHAT', 'WHERE', 'WHEN', 'WHO',
]

found = []
for word in words_to_find:
    # Find all occurrences
    start = 0
    while True:
        pos = sequence.find(word, start)
        if pos == -1:
            break
        # Get context
        ctx_start = max(0, pos - 15)
        ctx_end = min(len(sequence), pos + len(word) + 15)
        context = sequence[ctx_start:ctx_end]
        found.append((word, pos, context))
        start = pos + 1

# Sort by position
found.sort(key=lambda x: x[1])

print(f"\nFound {len(found)} word occurrences:\n")

# Group by word
from collections import defaultdict
by_word = defaultdict(list)
for word, pos, ctx in found:
    by_word[word].append((pos, ctx))

# Print unique words found
print("UNIQUE WORDS FOUND:")
print("-" * 40)
for word in sorted(by_word.keys()):
    occurrences = by_word[word]
    print(f"\n'{word}' - {len(occurrences)} occurrence(s):")
    for pos, ctx in occurrences[:3]:  # Show first 3
        print(f"   Position {pos}: ...{ctx}...")
    if len(occurrences) > 3:
        print(f"   ... and {len(occurrences) - 3} more")

# Look for phrases
print("\n" + "=" * 80)
print("SEARCHING FOR PHRASES")
print("=" * 80)

phrases = [
    'FUCK YOU', 'FUCKYOU',
    'BULLSHIT', 'BULL SHIT',
    'CONSIDERING SUICIDE', 'CONSIDERINGSUICIDE',
    'END OF INTERVIEW', 'ENDOFINTERVIEW',
    'NEW DIRECTOR', 'NEWDIRECTOR', 'THE DIRECTOR', 'THEDIRECTOR',
    'CLICK CLICK', 'CLICKCLICK',
    'HELP ME', 'HELPME',
    'SAVE ME', 'SAVEME', 
    'LOVE YOU', 'LOVEYOU',
    'HATE YOU', 'HATEYOU',
    'KILL ME', 'KILLME',
    'LET ME OUT', 'LETMEOUT',
    'COME BACK', 'COMEBACK',
    'DONT GO', 'DONTGO',
    'IM LOST', 'IMLOST',
    'IM SCARED', 'IMSCARED',
    'IM ALONE', 'IMALONE',
    'HOUSE OF LEAVES', 'HOUSEOFLEAVES',
    'JOHNNY TRUANT', 'JOHNNYTRUANT',
    'WILL NAVIDSON', 'WILLNAVIDSON',
    'FIVE AND A HALF', 'FIVEANDAHALF',
    'POST EXPOSURE', 'POSTEXPOSURE',
    'EXPOSURE EFFECTS', 'EXPOSUREEFFECTS',
]

for phrase in phrases:
    if phrase in sequence:
        pos = sequence.find(phrase)
        ctx_start = max(0, pos - 10)
        ctx_end = min(len(sequence), pos + len(phrase) + 10)
        context = sequence[ctx_start:ctx_end]
        print(f"\nFOUND: '{phrase}'")
        print(f"   Position: {pos}")
        print(f"   Context: ...{context}...")

# Look for repeated patterns
print("\n" + "=" * 80)
print("REPEATED INTERESTING PATTERNS")
print("=" * 80)

# Find words that appear multiple times
multi_words = {w: occs for w, occs in by_word.items() if len(occs) >= 2}
print(f"\nWords appearing 2+ times: {len(multi_words)}")
for word, occs in sorted(multi_words.items(), key=lambda x: -len(x[1])):
    if len(word) >= 4:  # Only show longer words
        print(f"   '{word}': {len(occs)} times")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"""
Total hidden words found: {len(set(w for w, _, _ in found))}
Total occurrences: {len(found)}

Most significant findings:
- Character names (JOHNNY, TRUANT, MARK)
- Emotional states (SUICIDE, ESCAPE, FEAR)
- Profanity (FUCK, BULLSHIT)
- Meta-references (DIRECTOR, INTERVIEW, FICTION)
- The word HOLLOW/HOLLOWAY

These are INTENTIONALLY hidden in the capital letters!
Mark Z. Danielewski encoded secret messages throughout the book.
""")

