import codecs
try:
    with codecs.open('requirements.txt', 'r', 'utf-16') as f:
        content = f.read()
    with codecs.open('req_utf8.txt', 'w', 'utf-8') as f:
        f.write(content)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
