# Web Scraping and Document Similarity using SimHash

## 📌 Project Overview

This project contains two Python programs:

1. Question 1 – Web Page Information Extractor  
2. Question 2 – Document Similarity using SimHash  

Both programs take input URLs from the command line and process web content.

---

# 🧾 Question 1 – Web Page Information Extractor

## 🔹 Problem Statement

Write a Python program that:

1. Takes a URL from the command line.
2. Fetches the web page.
3. Prints:
   - Page Title (without HTML tags)
   - Page Body (only text, no HTML tags)
   - All URLs (links) present on the page (one per line)

---

## 🔹 Concepts Used

- Command-line arguments using `sys.argv`
- HTTP requests using `requests`
- HTML parsing using `BeautifulSoup`
- Extracting:
  - `<title>` tag
  - `<body>` text
  - `<a href="">` links

---

## 🔹 How to Run (Question 1)

Install required libraries:

```
pip install requests beautifulsoup4
```

Run the program:

```
python Question1.py <url>
```

Example:

```
python Question1.py https://example.com
```

---

## 🔹 Output (Question 1)

The program prints:

- Page title
- Clean body text
- All hyperlinks found on the page

---

# 🧾 Question 2 – Document Similarity using SimHash

## 🔹 Problem Statement

Modify the program to:

1. Count the frequency of every word in the body of the document.
2. Implement a 64-bit polynomial rolling hash.
3. Compute SimHash for two web documents.
4. Print the number of common bits between the two SimHashes.

---

## 🔹 Definition of a Word

A word is defined as:

- A sequence of alphanumeric characters (letters and numbers)
- Case does NOT matter

Example:
- "Hello" and "hello" are treated as the same word.

---

## 🔹 Step-by-Step Approach

### Step 1: Extract Body Text

- Remove `<script>` and `<style>` tags.
- Extract only text from the `<body>` tag.

---

### Step 2: Word Frequency Count

- Convert text to lowercase.
- Use regular expression to extract alphanumeric words:
  
  `[a-z0-9]+`

- Store word counts in a dictionary:
  
  `word → frequency`

---

### Step 3: 64-bit Polynomial Rolling Hash

Hash formula:

```
hash(s) = Σ ( ord(s[i]) × p^i ) mod 2^64
```

Where:
- `p = 53`
- `m = 2^64`
- `ord(s[i])` is ASCII value of character

This converts each word into a 64-bit integer.

---

### Step 4: SimHash Computation

1. Create a vector of size 64.
2. For each word:
   - Compute its hash.
   - For each bit position:
     - If bit = 1 → add word frequency.
     - If bit = 0 → subtract word frequency.
3. If vector value > 0 → final bit = 1.
4. Otherwise → final bit = 0.

This produces a 64-bit fingerprint of the document.

---

### Step 5: Compare Two Documents

- XOR the two SimHashes.
- Count number of 1s in the XOR result (different bits).
- Compute:

```
Common bits = 64 - number_of_different_bits
```

---

## 🔹 How to Run (Question 2)

```
python Question2.py <url1> <url2>
```

Example:

```
python Question2.py https://example.com https://openai.com
```

---

## 🔹 Output (Question 2)

The program prints:

- Word frequency of first URL
- Word frequency of second URL
- Number of common bits between both SimHashes

---

# 🛠 Technologies Used

- Python 3
- requests
- BeautifulSoup
- Regular Expressions
- Bitwise Operations
- Hash Functions

---

# 📂 Project Structure

```
Question1.py
Question2.py
README.md
```

---

# 📚 Concepts Learned

- Web scraping
- HTML parsing
- Text processing
- Hash functions
- Bit manipulation
- SimHash algorithm
- Document similarity measurement
- Command-line argument handling

---

# ⚠️ Notes

- Only alphanumeric words are counted.
- Case sensitivity is ignored.
- Script and style content are removed before processing.
- SimHash uses 64-bit hashing.
- Output may be large for websites with a lot of text.

---

# 👨‍💻 Author

Bhaskar Mahato
