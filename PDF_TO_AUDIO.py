from PyPDF2 import PdfReader
from gtts import gTTS

# Correct path to your PDF file
pdf_path = "C:/Pdf_To_Audio/priya/PDF_TO_AUDIO.pdf"

# Output MP3 file name
output_file = "output_audio.mp3"

# Read the PDF
reader = PdfReader(pdf_path)
text = ""

for page in reader.pages:
    text += page.extract_text() + "\n"

# Convert text to speech
tts = gTTS(text=text, lang='en')
tts.save(output_file)

print(f"Audio created successfully: {output_file}")
