files = ["homework.pdf", "photo.jpg", "notes.txt", "screenshot.png", "report.docx", "vacation.jpeg"]
images = []
documents = []
others = []
for file in files:
  if file.endswith((".jpg", ".jpeg", ".png")):
    images.append(file)
  elif file.endswith((".pdf", ".txt", ".docx")):
    documents.append(file)
  else:
    others.append(file)

print("Images:", images)
print("Documents:", documents)
print("Others:", others)
    
    
      
