import streamlit as st
from retrieve import get_vector, translate_sentence

st.set_page_config(
    page_title="English → Tamil Translator",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 English → Tamil Translator")
st.caption("Meaning-based Tamil translation using RAG")

st.divider()

@st.cache_resource
def load_qdrant():
    return get_vector(
        urls="", #url
        api="" # api
    )

qdrant = load_qdrant()

sentence = st.text_input(
    "Enter an English sentence"
)

translate_btn = st.button("Translate")

if translate_btn and sentence:

    result = translate_sentence(sentence, qdrant)

    if result.strip() == "மொழிபெயர்ப்பு கிடைக்கவில்லை":
        st.error("Meaning not found in database")
    else:
        st.divider()
        st.subheader("Translation Result")

        for line in result.split("\n"):
            line = line.strip()
            if not line:
                continue

            if line.startswith("1."):
                st.markdown(f"**Sentence**  \n{line.split(':',1)[1]}")
            elif line.startswith("2."):
                st.markdown(f"**Direct Translation**  \n{line.split(':',1)[1]}")
            elif line.startswith("3."):
                st.markdown(f"**Actual Meaning**  \n{line.split(':',1)[1]}")
            elif line.startswith("4."):
                st.markdown(f"## Correct Tamil Translation\n{line.split(':',1)[1]}")

st.divider()
st.caption("Built using Streamlit • Qdrant • Groq")
