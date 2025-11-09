import streamlit as st
import requests
import json

# ==============================
# Ollama Configuration
# ==============================
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

# ==============================
# Function to connect to Ollama
# ==============================
def chat_with_ollama(prompt):
    payload = {"model": MODEL, "prompt": prompt, "stream": True}
    response = requests.post(OLLAMA_API_URL, json=payload, stream=True)
    full_response = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            full_response += data.get("response", "")
    return full_response.strip()

# ==============================
# Streamlit Chat UI
# ==============================
st.set_page_config(page_title="🆘 Emergency Assistant", page_icon="🚑", layout="centered")

st.title(" Emergency Guidance Chatbot")
st.caption("Your AI-powered emergency assistant — providing calm, step-by-step help during critical situations.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello 👋 I'm your Emergency Assistant. Please describe your situation briefly."}
    ]

# Display chat messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# ==============================
# Chat input box
# ==============================
if prompt := st.chat_input("Type your message here..."):
    # Save user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Build context
    conversation = "\n".join(
        [f"{m['role'].capitalize()}: {m['content']}" for m in st.session_state.messages]
    )
    full_prompt = (
        "You are an AI emergency assistant. "
        "Provide calm, step-by-step guidance for emergencies like fire, accidents, injuries, CPR, or natural disasters. "
        "If the situation is life-threatening, remind them to call local emergency numbers immediately.\n\n"
        + conversation
        + "\nAssistant:"
    )

    with st.chat_message("assistant"):
        with st.spinner("Responding..."):
            ai_response = chat_with_ollama(full_prompt)
            st.markdown(ai_response)

    # Save AI response
    st.session_state.messages.append({"role": "assistant", "content": ai_response})

# Footer
st.markdown("---")
st.caption("Built by Tamilselvan • Powered by Ollama + Llama3.2 🚑")
