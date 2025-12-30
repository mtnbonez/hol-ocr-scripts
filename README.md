# Background

My buddy [Jake](https://github.com/jjak415) and I got obsessed w/ "House of Leaves" on a whim (we originally heard about it through references in [MyHouse.wad](https://en.wikipedia.org/wiki/MyHouse.wad), an amazing psychological ~map~ experience for Doom II) and wanted to try out some methods to find patterns in the book. 

We started by using Tessaract OCR (shout out to `jbarlow83/ocrmypdf` - this Docker image did all of the legwork for us. Although, you could probably use something like Google Drive's built in OCR enricher) against our PDF version of the book & then had Claude Opus 4.5 (using Cursor, my weapon of choice right now) assist us with testing different theories we had.

The book is amazing, [go buy it](https://www.penguinrandomhouse.com/books/36526/house-of-leaves-by-mark-z-danielewski/). If you need help purchasing the book, hit us up and we'll see what we can do - we hope everyone can have as good of a time diving into this experimental masterpiece as we did.

This repo is mainly for us to keep track of what we've tested - enjoy!

# House of Leaves OCR Analysis Scripts

A collection of Python scripts for analyzing hidden patterns, acrostics, and encoded messages in the OCR'd text of Mark Z. Danielewski's *House of Leaves*.

## 📁 Project Structure

```
hol_ocr_scripts/
│
├── README.md
│
├── core/                          # 🔧 MAIN SCRIPTS (run these)
│   ├── first_character.py         # Extract first letter of every word from PDF
│   └── find_words.py              # Find English words in the acrostic sequence
│
├── analysis/                      # 📊 ANALYSIS SCRIPTS
│   ├── analyze_capitals.py        # Extract & analyze capital letters from PDF
│   ├── analyze_capitals_common.py
│   ├── analyze_capitals_filtered.py
│   ├── analyze_capitals_pages.py
│   ├── find_patterns.py           # Find repeating patterns, letter runs, etc.
│   ├── analyze_photographers.py   # Analyze photographer names for anagrams/codes
│   ├── analyze_page633.py         # Deep analysis of specific pages
│   ├── deep_analysis_633.py
│   ├── find_more_words.py
│   └── extract_surnames.py        # Extract surname patterns
│
├── output/                        # 📄 OUTPUT FILES
│   ├── acrostic_output.txt        # Raw acrostic sequence (first letters)
│   ├── found_words_greedy.txt     # Words found (non-overlapping) ⬅️ MAIN OUTPUT
│   ├── found_words_overlapping.txt
│   ├── found_words.txt            # Copy of last run
│   ├── capitals_analysis.txt      # Capital letter analysis results
│   ├── capitals_with_pages.txt
│   ├── photographers.txt          # Photographer list analysis
│   └── pattern_analysis.txt       # Pattern findings
│
└── data/                          # 📦 DATA FILES
    ├── HOL_OCR.pdf                # Source PDF (place your OCR'd PDF here) - removed for copyright reasons ofc.
    ├── page_map.json              # Maps sequence position → PDF page number
    └── source_words.json          # Original words that form each acrostic letter
```

---

## 🚀 Quick Start

### 1. Setup
Place your OCR'd PDF in the `data/` folder as `HOL_OCR.pdf`

### 2. Extract First Letters from PDF
```bash
cd core
python first_character.py
```
This creates:
- `output/acrostic_output.txt` - The sequence of first letters
- `data/page_map.json` - Position-to-page mapping
- `data/source_words.json` - Original words for each letter

### 3. Find English Words in the Sequence
```bash
cd core

# Default: 2+ letter words, common short words only
python find_words.py --mode greedy

# Find ALL possible words (overlapping)
python find_words.py --mode overlapping

# Only 5+ letter words
python find_words.py --mode greedy --min-length 5

# Include obscure dictionary words for 2-3 letters
python find_words.py --mode greedy --all-words
```

---

## 📖 What Each Script Does

### `core/first_character.py`
Extracts the **first letter of every word** from the OCR'd PDF. This is the foundation for acrostic analysis - checking if the first letters spell out hidden messages.

### `core/find_words.py`
Searches the acrostic sequence for English words. Two modes:

| Mode | Description |
|------|-------------|
| `greedy` | Finds longest word at each position, moves past it (non-overlapping) |
| `overlapping` | Finds ALL words at every position (characters reused) |

**Output format:**
```
IRONIES
  Position: 67177
     Pages: p.146
    Source: in | return | open | nights | inviting | everyones | song
```

### `analysis/analyze_capitals.py`
Extracts only CAPITAL LETTERS from the PDF and searches for hidden words/patterns in that sequence.

### `analysis/find_patterns.py`
Looks for:
- Repeating sequences
- Letter runs (XXXXX)
- Unusual frequency patterns
- Potential encoded messages

### `analysis/analyze_photographers.py`
Analyzes the list of photographer names in the book for:
- Anagrams (e.g., LIZA SPEEN = PENALIZES)
- Misspellings that might be intentional
- Hidden numbers or codes

---

## 🔍 Key Findings

### Interesting Acrostic Words Found
| Word | Page | Source Words |
|------|------|--------------|
| IRONIES | p.146 | in \| return \| open \| nights \| inviting \| everyones \| song |
| CHATS | p.1 | could \| have \| anticipated \| the \| small |
| HINTS | p.38 | head \| Its \| not \| the \| same |
| SHOAT | p.1 | small \| home \| on \| Ash \| Tree |

*(Run the scripts to see the full list of 23,000+ words found)*

---

## 📋 Requirements

- Python 3.x
- PyMuPDF (`pip install pymupdf`)
- Internet connection (for downloading word list on first run)

```bash
pip install pymupdf
```

---

## 💡 Tips

1. **Finding a word in the PDF**: The `Pages` field tells you which PDF page(s) the word spans. The `Source` field shows the actual words whose first letters form the acrostic.

2. **PDF page vs Book page**: The page numbers are PDF page numbers (position in file), not the printed book page numbers. You may need to adjust based on front matter.

3. **Overlapping mode**: Use this to find ALL possible hidden words, even if they share letters. Good for finding intentional encodings.

4. **Common vs All words**: By default, 2-3 letter words are filtered to common conversational English to reduce noise. Use `--all-words` for the complete dictionary.

---

## 🔮 Future Ideas

- [ ] Add book page number offset support
- [ ] Export findings to CSV/Excel
- [ ] Web interface for searching
- [ ] Cross-reference with known HOL Easter eggs
- [ ] Analyze Johnny Truant's footnotes separately

---

*Created for analyzing House of Leaves by Mark Z. Danielewski*
