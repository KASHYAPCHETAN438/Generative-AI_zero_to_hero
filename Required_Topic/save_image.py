import json, base64

path = "RAG_And_Langchain/1_Langchain_Model_And_API_Keys.ipynb"

with open(path, encoding="utf-8") as f:
    nb = json.load(f)

count = 0
for number, cell in enumerate(nb["cells"], start=1):
    for name, data in cell.get("attachments", {}).items():
        for mime, encoded in data.items():
            ext = mime.split("/")[-1]
            filename = f"cell{number}_{count}.{ext}"
            with open(filename, "wb") as img:
                img.write(base64.b64decode(encoded))
            print("Saved:", filename)
            count += 1

print("Total images:", count)