from collections import Counter
import re

def analyze(text: str) -> dict:
    words = re.findall(r"[A-Za-z0-9_']+", text.lower())
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    return {
        "characters": len(text),
        "characters_without_spaces": sum(not c.isspace() for c in text),
        "words": len(words),
        "sentences": len(sentences),
        "unique_words": len(set(words)),
        "top_words": Counter(words).most_common(5),
    }

def main():
    print("Paste text below. Finish with a line containing only END.")
    lines = []
    while True:
        line = input()
        if line == "END": break
        lines.append(line)
    result = analyze("\n".join(lines))
    for key, value in result.items(): print(f"{key.replace('_', ' ').title()}: {value}")

if __name__ == "__main__": main()
