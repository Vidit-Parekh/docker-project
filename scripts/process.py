import os
import re
import socket
from collections import Counter

DATA_DIR = "/home/data"
OUTPUT_DIR = "/home/data/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "result.txt")

def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def tokenize(text, handle_contractions=False):
    """Extract words from text, optionally splitting contractions."""
    if handle_contractions:
        # Split contractions: e.g., I'm -> I m, can't -> can t
        text = re.sub(r"([a-zA-Z])'([a-zA-Z])", r"\1 \2", text)
    # Remove non-alpha characters and split
    words = re.findall(r"[a-zA-Z]+", text.lower())
    return words

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return socket.gethostbyname(socket.gethostname())

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if_path   = os.path.join(DATA_DIR, "IF.txt")
    aruw_path = os.path.join(DATA_DIR, "AlwaysRememberUsThisWay.txt")

    # ── Read files ──────────────────────────────────────────────────────────
    if_text   = read_file(if_path)
    aruw_text = read_file(aruw_path)

    # ── a. Word counts ──────────────────────────────────────────────────────
    if_words   = tokenize(if_text)
    aruw_words = tokenize(aruw_text, handle_contractions=True)

    if_count   = len(if_words)
    aruw_count = len(aruw_words)

    # ── b. Grand total ──────────────────────────────────────────────────────
    grand_total = if_count + aruw_count

    # ── c. Top 3 words in IF.txt ────────────────────────────────────────────
    if_top3 = Counter(if_words).most_common(3)

    # ── d. Top 3 words in AlwaysRememberUsThisWay.txt (contractions split) ──
    aruw_top3 = Counter(aruw_words).most_common(3)

    # ── e. IP address ───────────────────────────────────────────────────────
    ip_address = get_ip()

    # ── f. Build result string ──────────────────────────────────────────────
    lines = [
        "=" * 55,
        "           DOCKER PROJECT — RESULTS",
        "=" * 55,
        "",
        "── Word Counts ─────────────────────────────────────────",
        f"  IF.txt                  : {if_count} words",
        f"  AlwaysRememberUsThisWay : {aruw_count} words",
        f"  Grand Total             : {grand_total} words",
        "",
        "── Top 3 Most Frequent Words in IF.txt ─────────────────",
    ]
    for rank, (word, count) in enumerate(if_top3, 1):
        lines.append(f"  {rank}. '{word}' — {count} times")

    lines += [
        "",
        "── Top 3 Most Frequent Words in AlwaysRememberUsThisWay.txt",
        "   (contractions split into individual words) ──────────",
    ]
    for rank, (word, count) in enumerate(aruw_top3, 1):
        lines.append(f"  {rank}. '{word}' — {count} times")

    lines += [
        "",
        "── Network ─────────────────────────────────────────────",
        f"  Container IP Address    : {ip_address}",
        "",
        "=" * 55,
    ]

    result = "\n".join(lines)

    # Write to file
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(result)

    # Print to console
    print(result)

if __name__ == "__main__":
    main()
