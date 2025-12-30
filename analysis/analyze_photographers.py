import re
import collections

text = open('photographers.txt', 'r', encoding='utf-8').read()

# Check for embedded numbers
numbers = re.findall(r'\b\d+\b', text)
print('Embedded numbers found:', numbers)

# Check anagram: LIZA SPEEN vs PENALIZES
liza = sorted('LIZASPEEN')
penalizes = sorted('PENALIZES')
print(f'\nLIZA SPEEN sorted:  {liza}')
print(f'PENALIZES sorted:   {penalizes}')
print(f'Match: {liza == penalizes}')

# Check George Citcherson letter frequencies
gc = 'GEORGECITCHERSON'
gc_count = collections.Counter(gc)
print(f'\nGeorge Citcherson ({len(gc)} letters):')
print(f'Letter counts: {dict(gc_count)}')

# Check some potential anagram targets
targets = [
    'ORCHESTERING GO',
    'RICHEST GONGERS', 
    'REORCHESTORING',
    'THE RECOGNISERS',
    'SECRET HORINGER',
]
for t in targets:
    t_clean = t.replace(' ', '')
    if sorted(t_clean) == sorted(gc):
        print(f'ANAGRAM MATCH: {t}')

# Look for misspellings
print('\n--- Checking known misspellings ---')
misspellings = [
    ('Emestine', 'Ernestine'),
    ('Berencie Abbot', 'Berenice Abbott'),
    ('Dorthea Lange', 'Dorothea Lange'),
]
for wrong, right in misspellings:
    if wrong in text:
        print(f'Found: "{wrong}" (should be "{right}")')

# Check what 389506 might mean
print('\n--- Unusual number 389506 ---')
if '389506' in text:
    idx = text.find('389506')
    print(f'Context: ...{text[idx-30:idx+40]}...')

# Lines with standalone numbers
print('\n--- Standalone number lines ---')
lines = text.split('\n')
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    if stripped.isdigit():
        print(f'Line {i}: "{stripped}"')

