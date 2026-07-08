import streamlit as st
from main import chat
from pypdf import PdfReader
# import camelot

full_text = ""
if chat.files:
    for file in chat.files:
         if file.name.lower().endswith(".pdf"):
            reader = PdfReader(file)
            for page in reader.pages:
                full_text += page.extract_text()
            print(full_text)
        
            # print(file.text)

