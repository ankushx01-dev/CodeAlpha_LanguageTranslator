import streamlit as st
from deep_translator import GoogleTranslator

# Page Config
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS - Adapts to both Light and Dark themes natively
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    
    /* Better button styling with hover effects */
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        font-weight: bold;
        font-size: 16px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: scale(1.02);
    }
    
    /* Beautiful translation box that respects Streamlit's theme */
    .translated-box {
        padding: 20px;
        border-radius: 10px;
        background-color: var(--secondary-background-color); 
        color: var(--text-color);
        font-size: 18px;
        border: 1px solid var(--primary-color);
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 10px;
    }

    /* Footer styling */
    .footer-container {
        text-align: center;
        margin-top: 40px;
        padding-top: 20px;
        border-top: 1px solid rgba(128, 128, 128, 0.2);
    }
    .footer-text {
        color: #888888;
        font-size: 14px;
        margin-bottom: 10px;
    }
    .social-links {
        display: flex;
        justify-content: center;
        gap: 20px;
    }
    .social-links a {
        color: #888888;
        text-decoration: none;
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 14px;
        transition: color 0.2s ease;
    }
    .social-links a:hover {
        color: var(--primary-color);
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'translated_text' not in st.session_state:
    st.session_state.translated_text = ""

# Title
st.title(" AI Language Translator")
st.markdown("Translate text between multiple languages instantly.")

# Languages Dictionary 
source_languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Punjabi": "pa",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Russian": "ru",
    "Arabic": "ar"
}

target_languages = {k: v for k, v in source_languages.items() if v != "auto"}

# Text Input
text = st.text_area(
    "Enter Text",
    height=150,
    placeholder="Type or paste the text you want to translate here..."
)

# Language Selection
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        list(source_languages.keys())
    )

with col2:
    target_lang = st.selectbox(
        "Target Language",
        list(target_languages.keys()),
        index=1 
    )

# Translate Button
if st.button("Translate "):
    if not text.strip():
        st.warning("Please enter some text to translate.")
    elif source_languages[source_lang] == target_languages[target_lang]:
        st.warning(" Source and Target languages are the same!")
    else:
        with st.spinner("Translating..."):
            try:
                translator = GoogleTranslator(
                    source=source_languages[source_lang],
                    target=target_languages[target_lang]
                )
                st.session_state.translated_text = translator.translate(text)
            except Exception as e:
                st.error(f" Error during translation: {e}")

# Display Translation
if st.session_state.translated_text:
    st.subheader("Translated Text")
    
    st.markdown(
        f"""
        <div class="translated-box">
            {st.session_state.translated_text}
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.caption("Hover over the box below to easily copy the text:")
    st.code(st.session_state.translated_text, language="text")

# Professional Footer
st.markdown(
    """
    <div class="footer-container">
        <div class="footer-text">Built with ❤️ using Streamlit and Google Translator</div>
        <div class="social-links">
            <a href="https://github.com/ankushx01-dev" target="_blank">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                    <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8"/>
                </svg>
                GitHub
            </a>
            <a href="https://www.linkedin.com/in/ankush-rana-x01" target="_blank">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                    <path d="M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z"/>
                </svg>
                LinkedIn
            </a>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)