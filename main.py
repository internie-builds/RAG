from openai import OpenAI
import streamlit as st
from pypdf import PdfReader

st.title("chatbot")
st.header("Your personal legal advisor")
chat = st.chat_input("Say Something" , accept_file = True)

#
if "content_list" not in st.session_state:
    st.session_state.content_list =[]
if chat:
    if chat.text:
        chat_list = {
            "role": "user",
            "content": chat.text
        }
        st.session_state.content_list.append(chat_list)
        # if chat.file:
        #     pass

        client = OpenAI(
                api_key="given", 
                base_url="https://api.groq.com/openai/v1",
            )
        response = client.chat.completions.create(
                messages= st.session_state.content_list,
                model="llama-3.3-70b-versatile", # <-- This MUST be a valid Groq model identifier
            )
        content = response.choices[0].message.content
        llm_list ={
            "role": "assistant",
            "content":content
        }
        st.session_state.content_list.append(llm_list)
    if chat.files:
        full_text = ""
        if chat.files:
            for file in chat.files:
                if file.name.lower().endswith(".pdf"):
                    reader = PdfReader(file)
                    for page in reader.pages:
                        full_text += page.extract_text()
                    print(full_text)

        
            # print(file.text)
print("=============================================")
print(type(chat))
print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
# print(chat)
print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(dir(chat))
print("=============================================")
    # if [item["content"] for item in st.session_state.content_list if item.get("role") == "user"]:
# with st.chat_message("user"): st.write(item["content"] for item in st.session_state.content_list if item.get("role") == "user")
    # elif [item["content"] for item in st.session_state.content_list if item.get("role") == "assistant"]:
# with st.chat_message("assistant"): st.write(item["content"] for item in st.session_state.content_list if item.get("role") == "assistant")
    # else:
    #     st.write("We have a problem")
for item in st.session_state.content_list:
    if item["role"] == "user":
        with st.chat_message("user"): st.write(item["content"])
    elif item["role"] == "assistant":
        with st.chat_message("assistant"): st.write(item["content"])


# st.write(st.session_state.content_list)