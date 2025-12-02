import json

def safe_json(text):
    try:
        return json.loads(text)
    except:
        return None

if __name__ == "__main__":
    raw = '{"benefits":["easy","fast","community"]}'
    print(safe_json(raw))
