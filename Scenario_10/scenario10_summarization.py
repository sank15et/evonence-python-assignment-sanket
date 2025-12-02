import re

def enforce(summary, max_words=50):
    sentences = re.split(r"(?<=[.!?])\s+", summary.strip())
    out = []
    words = 0
    for s in sentences:
        c = len(s.split())
        if words + c <= max_words:
            out.append(s)
            words += c
        else:
            break
    return " ".join(out)

if __name__ == "__main__":
    text = "Govt announced a new policy. It will help small businesses."
    print(enforce(text))
