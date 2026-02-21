import os
import re
import json

INPUT_FOLDER = "data"
OUTPUT_FOLDER = "tokenized"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def tokenize(text):
    # simple word-level tokenizer
    tokens = re.findall(r'\b\w+\b', text.lower())
    return tokens

for filename in os.listdir(INPUT_FOLDER):
    if filename.endswith(".txt"):
        path = os.path.join(INPUT_FOLDER, filename)
        
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        
        tokens = tokenize(text)
        
        output_path = os.path.join(
            OUTPUT_FOLDER,
            filename.replace(".txt", "_tokens.json")
        )
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(tokens, f, indent=2)

print("Tokenisation complete.")
