from flask import Flask, request, jsonify

from e2 import getdic, frdic, decode
import extract

app = Flask(__name__)

# -----------------------
# COMPRESS
# -----------------------
@app.route('/compress94', methods=['POST'])
def compress94():
    files = request.files.getlist("files")

    if not files:
        return jsonify({"error": "No files"}), 400

    # STEP 1: combine all text
    full_text = ""
    file_contents = {}

    for file in files:
        content = file.read().decode()
        file_contents[file.filename] = content
        full_text += content + " "

    # STEP 2: build dictionary
    dic = getdic(full_text)

    # STEP 3: compress each file (PLAIN TEXT)
    compressed_files = {}
    for name, content in file_contents.items():
        encoded = frdic(content, dic)
        compressed_files[name] = encoded   # 🔥 NO BASE64

    # STEP 4: compress dictionary (PLAIN TEXT)
    dict_string = extract.dictshrink(list(dic.keys()))

    return jsonify({
        "files": compressed_files,
        "dictionary": dict_string
    })


# -----------------------
# DECOMPRESS
# -----------------------
@app.route('/decompress94', methods=['POST'])
def decompress94():
    data = request.json

    files = data["files"]
    dict_string = data["dictionary"]

    # STEP 1: reconstruct dictionary
    dic = extract.dictextract(dict_string)

    # STEP 2: decode files (PLAIN TEXT)
    output_files = {}

    for name, compressed_text in files.items():
        original = decode(compressed_text, dic)
        output_files[name] = original

    return jsonify({
        "files": output_files
    })


if __name__ == '__main__':
    app.run()