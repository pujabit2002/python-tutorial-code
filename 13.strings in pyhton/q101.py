"""
Q101: File Type Check
Take a filename as input (like 
.docx, or 
report.pdf). Check if it ends with 
.txt and print the file type.
"""
filename="report.pdf"
if filename.endswith(".pdf") or filename.endswith(".docx") or filename.endswith(".txt"):
    print("valid file")
else:
    print("Invalid file")



