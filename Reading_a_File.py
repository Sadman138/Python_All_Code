file= open("students.txt","r+")

text=file.read()
print(text)
size= len(text)
print(size)
print(file.readlines())
file.close()
