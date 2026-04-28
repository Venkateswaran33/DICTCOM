#  Custom Base-94 Text Compressor API

This project provides a **high-efficiency text compression system** using a custom Base-94 encoding scheme. It exposes two REST APIs:

- /compress94 → Compress multiple text files  
- /decompress94 → Restore original text  

---

##  Overview

The system works in 3 main steps:

### Compression
1. Combine input text
2. Build a dictionary of unique words
3. Replace words with compact Base-94 encoded indices
4. Compress dictionary separately

### Decompression
1. Reconstruct dictionary
2. Decode compressed text using dictionary mapping

---

## 📡 API Endpoints

---

## 🔹 1. /compress94

### Method:
POST

### Content-Type:
multipart/form-data

---

###  Request

#### cURL Example:
    curl -X POST http://localhost:5000/compress94 \
      -F "files=@file1.txt" \
      -F "files=@file2.txt"

#### Python Example:
```Python
    import requests

    files = [
        ('files', open('file1.txt', 'rb')),
        ('files', open('file2.txt', 'rb'))
    ]

    response = requests.post("http://localhost:5000/compress94", files=files)
    print(response.json())

```
###  Response
```Json
    {
      "files": {
        "file1.txt": "k!A~2B...",
        "file2.txt": "9@d#L..."
      },
      "dictionary": "compressed_dictionary_string_here"
    }

```

### 📌 Description

- Accepts multiple text files  
- Builds a global dictionary  
- Replaces words with Base-94 encoded tokens  
- Returns:
  - Compressed file contents  
  - Compressed dictionary (required for decoding)  

---

## 🔹 2. /decompress94

### Method:
POST

### Content-Type:
application/json

---

###  Request

#### JSON Format:
```Json
    {
      "files": {
        "file1.txt": "k!A~2B...",
        "file2.txt": "9@d#L..."
      },
      "dictionary": "compressed_dictionary_string_here"
    }
```
#### cURL Example:
    curl -X POST http://localhost:5000/decompress94 \
      -H "Content-Type: application/json" \
      -d '{
        "files": {
          "file1.txt": "k!A~2B..."
        },
        "dictionary": "compressed_dictionary_string_here"
      }'

#### Python Example:
```Json
    import requests

    data = {
        "files": {
            "file1.txt": "k!A~2B..."
        },
        "dictionary": "compressed_dictionary_string_here"
    }

    response = requests.post(
        "http://localhost:5000/decompress94",
        json=data
    )

    print(response.json())

```

###  Response
```Json

    {
      "files": {
        "file1.txt": "This is the original text content..."
      }
    }

```

## ⚙️ Usage Flow

### 🔸 Compression
1. Send files → /compress94  
2. Receive compressed files + dictionary  
3. Store both safely  

### 🔸 Decompression
1. Send compressed files + dictionary → /decompress94  
2. Receive original files  

---

## 🧠 Important Notes

- Dictionary is mandatory for decompression  
- Supports multiple files in one request  
- Works best with repetitive text  
- Input must be valid UTF-8 text  

---

## 📂 Internal Components

- getdic() → Builds word dictionary  
- frdic() → Encodes text using dictionary  
- dictshrink() → Compresses dictionary  
- dictextract() → Reconstructs dictionary  
- decode() → Restores original text  

---

## ▶️ Running the Server

    python app.py

Server runs at:
    http://localhost:5000

---

## 💡 Example Use Cases

- Compress large logs before storage  
- Reduce payload size for APIs  
- Custom NLP preprocessing pipelines  

---

## 🛠 Future Improvements

- File download endpoints  
- Binary compression support  
- Streaming compression  
- Dictionary caching
