import re

with open ("sample.txt" , "r") as file :
    content = file.read()
    print(content)


pattern = r"\b[A-Z][a-zA-Z]*\b"

words = re.findall(pattern , content)

for w in words:
    print(w)


with open ("result_sample.txt" , "w") as output_file :
    for word in words:
        output_file.write(word + "\n")