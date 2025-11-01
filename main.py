import requests
import streamlit as st

st.set_page_config(page_title="Simple AI Chatbot (Kong API)", layout="centered")
st.title("Simple AI Chatbot (Kong API)")
st.write("""
This chatbot uses Llama for normal queries and switches to Gemini for complex ones.
Complex queries are detected if your question is long or contains keywords like 'analyze', 'summarize', or 'explain'.
""")

def classify_query_with_llama(query: str) -> str:
    classification_prompt = (
        f"Classify the following question as 'easy' or 'complex'. "
        f"Only reply with 'easy' or 'complex'.\nQuestion: {query}"
    )
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": classification_prompt}
    ]
    response = requests.post(
        "http://localhost:8000/llama",
        json={"messages": messages}
    )
    print("Llama classification response:", response.json())
    result = response.json()["choices"][0]["message"]["content"].strip().lower()
    return result

def llama_response(prompt: str) -> str:
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
    response = requests.post(
        "http://localhost:8000/llama",
        json={"messages": messages}
    )
    print("Llama response:", response.json())
    result = response.json()["choices"][0]["message"]["content"]
    return result

def gemini_response(prompt: str) -> str:
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
    response = requests.post(
        "http://localhost:8000/gemini",
        json={"messages": messages}
    )
    print("Gemini response:", response.json())
    result = response.json()["choices"][0]["message"]["content"]
    return result

user_input = st.text_area("Your question", "")

if st.button("Ask"):
    if user_input.strip():
        classification = classify_query_with_llama(user_input)
        st.text(f"Classified as: **{classification}**")
        if classification == "complex":
            result = gemini_response(user_input)
            st.markdown("**Gemini response:**")
        else:
            result = llama_response(user_input)
            st.markdown("**Llama response:**")
        st.write(result)