import re

text = open('photographers.txt', 'r', encoding='utf-8').read()

# Clean up the text - remove photo titles in parentheses with quotes
text = re.sub(r'\([^)]*"[^"]*"[^)]*\)', '', text)
# Remove years in parentheses
text = re.sub(r'\([^)]*\d{4}[^)]*\)', '', text)

# Split on common separators: commas, semicolons, "and"
# First replace newlines with spaces
text = text.replace('\n', ' ')

# Split by comma, semicolon, or " and "
parts = re.split(r'[,;]|\s+and\s+', text)

surnames = []
full_names = []

for part in parts:
    part = part.strip()
    # Skip empty, pure numbers, or very short entries
    if not part or part.isdigit() or len(part) < 3:
        continue
    
    # Skip entries that look like titles/descriptions
    if part.startswith(('See ', 'Not to mention', 'also ', 'as well as')):
        continue
    
    # Clean up common suffixes
    part = re.sub(r'\s+(Jr\.|Sr\.|II|III|IV)$', '', part)
    
    # Remove anything in parentheses (nicknames etc)
    part = re.sub(r'\([^)]*\)', '', part).strip()
    
    # Skip if it doesn't look like a name (should have at least 2 words usually)
    words = part.split()
    if len(words) < 2:
        continue
    
    # Get the last word as surname (simplified approach)
    surname = words[-1]
    
    # Skip if surname doesn't start with a letter
    if not surname or not surname[0].isalpha():
        continue
    
    surnames.append(surname)
    full_names.append(part)

print(f"Found {len(surnames)} photographer surnames\n")

# Get first letter of each surname
first_letters = ''.join([s[0].upper() for s in surnames])

print("First letter of each surname:")
print(first_letters)
print()

# Print in chunks of 50 for readability
print("\nIn chunks of 50:")
for i in range(0, len(first_letters), 50):
    chunk = first_letters[i:i+50]
    print(f"{i+1:4d}: {chunk}")

# Also print the surnames with their first letters for verification
print("\n\nFull list (first 50 names for verification):")
for i, (name, surname) in enumerate(zip(full_names[:50], surnames[:50])):
    print(f"{i+1:3d}. {name:40s} -> {surname:20s} [{surname[0].upper()}]")

print(f"\n... and {len(surnames) - 50} more names")

# Search for hidden words in the sequence
print("\n" + "="*60)
print("HIDDEN WORDS SEARCH")
print("="*60)

words_to_find = ['LOVE','HATE','HOUSE','LEAVES','DARK','LIGHT','FEAR','DEATH','ECHO','VOID',
         'HOLLOW','LOST','FOUND','TRUTH','LIES','MAZE','DOOR','WALL','ROOM','STAIRS',
         'HALL','COLD','FIRE','BURN','BLOOD','SOUL','HEART','MIND','TIME','WAIT',
         'ONLY','WIND','SAID','MEAN','DEAD','ALL','BUT','WHO','YOU','NOW','FOR',
         'THE','ARE','THEY','VAMP','VAMPIRE','LIST','LONG','SALUT','MEMORIES','HE']

found_words = []
for w in sorted(set(words_to_find)):
    if w in first_letters:
        pos = first_letters.find(w)
        found_words.append((pos, w))
        
for pos, w in sorted(found_words):
    print(f"  Position {pos:3d}: {w}")

print("\n" + "="*60)
print("HIGHLIGHTED READABLE PHRASES")
print("="*60)
# Known phrases
phrases = [
    (5, "LONGLIST", "LONG LIST"),
    (24, "SALUT", "SALUT (French greeting)"),
    (150, "HESAIDMEMORIESMEANALLBUTTHEYAREALLDEADWHOYOU", "HE SAID MEMORIES MEAN ALL BUT THEY ARE ALL DEAD WHO YOU"),
    (357, "IWATNOWFORONLYTHEWIND", "I WA[I]T NOW FOR ONLY THE WIND"),
]
for pos, code, readable in phrases:
    print(f"\n  Position {pos}: \"{readable}\"")
