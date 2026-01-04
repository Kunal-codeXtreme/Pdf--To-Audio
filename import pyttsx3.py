import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

book = askopenfilename()

pdfreader = PyPDF2.PdfReader(book)
pages = len(pdfreader.pages)

engine = pyttsx3.init()

for num in range(pages):
    text = pdfreader.pages[num].extract_text()
    engine.say(text)

engine.runAndWait()
