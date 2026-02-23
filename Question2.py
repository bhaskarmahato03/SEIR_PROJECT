import sys
import re
import requests
from bs4 import BeautifulSoup


# Check command line input
if len(sys.argv) != 3:
    print("Usage: python file_name.py <url1> <url2>")
    sys.exit(1)

url_a = sys.argv[1]
url_b = sys.argv[2]


# Function to extract body text
def extract_body(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # remove script and style content
    for element in soup(["script", "style"]):
        element.decompose()

    if soup.body:
        body_text = soup.body.get_text(separator=" ", strip=True)
    else:
        body_text = soup.get_text(separator=" ", strip=True)

    return body_text


# Count frequency of words
def build_frequency(text_data):
    text_data = text_data.lower()
    word_list = re.findall(r"[a-z0-9]+", text_data)

    frequency_map = {}

    for word in word_list:
        if word in frequency_map:
            frequency_map[word] += 1
        else:
            frequency_map[word] = 1

    return frequency_map


# 64-bit polynomial rolling hash
def compute_hash(word):
    base = 53
    mod_value = 2**64

    hash_result = 0
    multiplier = 1

    for character in word:
        hash_result = (hash_result + ord(character) * multiplier) % mod_value
        multiplier = (multiplier * base) % mod_value

    return hash_result


# SimHash computation
def generate_simhash(freq_map):
    bit_scores = [0] * 64

    for word, freq in freq_map.items():
        word_hash = compute_hash(word)

        for bit_position in range(64):
            if (word_hash >> bit_position) & 1:
                bit_scores[bit_position] += freq
            else:
                bit_scores[bit_position] -= freq

    final_fingerprint = 0

    for bit_position in range(64):
        if bit_scores[bit_position] > 0:
            final_fingerprint |= (1 << bit_position)

    return final_fingerprint


#  first Link
text_a = extract_body(url_a)
freq_a = build_frequency(text_a)
simhash_a = generate_simhash(freq_a)

# second Link
text_b = extract_body(url_b)
freq_b = build_frequency(text_b)
simhash_b = generate_simhash(freq_b)

# Compare the two SimHash values
xor_result = simhash_a ^ simhash_b
different_bits_count = bin(xor_result).count("1")
common_bits_count = 64 - different_bits_count


print("\nWord Frequency for First URL:")
for word, count in freq_a.items():
    print(word, ":", count)

print("\nWord Frequency for Second URL:")
for word, count in freq_b.items():
    print(word, ":", count)

print("\nNumber of common bits:", common_bits_count)