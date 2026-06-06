import streamlit as st
from groq import Groq
from duckduckgo_search import DDGS
from pypdf import PdfReader

# =====================================
# CONFIG
# =====================================

GROQ_API_KEY = ""

client = Groq(
    api_key=GROQ_API_KEY
)

st.set_page_config(
    page_title="Hackathon AI Assistant",
    layout="wide"
)
st.markdown("""
<style>
/* User Message */
[data-testid="stChatMessage"] {
    color: white !important;
}

/* Assistant Message */
[data-testid="stChatMessageContent"] {
    color: white !important;
    font-size: 18px !important;
}

/* Markdown text inside messages */
[data-testid="stMarkdownContainer"] p {
    color: white !important;
}

/* All chat text */
.stChatMessage {
    color: white !important;
}

/* Code blocks */
code {
    color: #8cbcff !important;
}
/* Hide Streamlit Header */
header{
    visibility:hidden;
}

[data-testid="stToolbar"]{
    display:none;
}

[data-testid="stDecoration"]{
    display:none;
}

/* Main Background */
.stApp{
    background:
    radial-gradient(circle at top,
    #0f2248,
    #071124 70%);
}

/* Sidebar */
[data-testid="stSidebar"]{
    background:#071633;
    border-right:1px solid rgba(255,255,255,.08);
}

/* Buttons */
.stButton button{
    width:100%;
    height:50px;

    border:none;
    border-radius:14px;

    background:#2f6df5;
    color:white;

    font-weight:600;

    transition:.3s;
}

.stButton button:hover{
    transform:translateY(-2px);
}

/* Chat Input */
[data-testid="stChatInput"]{
    border-radius:18px;
}

/* Scrollbar */

::-webkit-scrollbar{
    width:8px;
}

::-webkit-scrollbar-thumb{
    background:#2957d9;
    border-radius:20px;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #071124,
        #0d1f40
    );
}

[data-testid="stSidebar"]{
    background:#081634;
}

.stButton button{
    background:#2f6df5;
    color:white;
    border:none;
    border-radius:12px;
}
/* ALL TEXT WHITE */
html, body, p, span, label, div, h1, h2, h3, h4, h5, h6 {
    color: white !important;
}

/* SIDEBAR TEXT */
[data-testid="stSidebar"] * {
    color: white !important;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] * {
    color: white !important;
}

/* Upload button */
[data-testid="stFileUploader"] button {
    background: #2f6df5 !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
}

/* Upload area */
[data-testid="stFileUploaderDropzone"] {
    background: #16243d !important;
    border: 2px dashed #2f6df5 !important;
    color: white !important;
}

/* Browse Files text */
[data-testid="stFileUploaderDropzone"] * {
    color: white !important;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4 {
    color: #8cbcff !important;
}

/* Chat text */
[data-testid="stChatMessageContent"] * {
    color: white !important;
}

/* Input box */
[data-testid="stChatInput"] textarea {
    color: white !important;
}

/* Placeholder */
textarea::placeholder {
    color: #b8c7e0 !important;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# WEB SEARCH
# =====================================

def web_search(query):

    try:

        with DDGS() as ddgs:

            results = list(
                ddgs.text(
                    query,
                    max_results=5
                )
            )

        output = ""

        for result in results:

            output += result.get("title", "") + "\n"
            output += result.get("body", "") + "\n\n"

        return output

    except Exception as e:

        return f"Search Error: {e}"

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("# 🤖 AskNeesh")

    st.button(
        "➕ New Chat",
        use_container_width=True
    )

    st.divider()

    st.markdown("### Recent Chats")

    for i in range(1,6):
        st.button(
            f"💬 Chat {i}",
            use_container_width=True
        )

    st.divider()

    uploaded_file = st.file_uploader(
        "📄 Upload PDF",
        type=["pdf"]
    )
# =====================================
# PDF TEXT EXTRACTION
# =====================================

pdf_text = ""

if uploaded_file:

    try:

        reader = PdfReader(uploaded_file)

        for page in reader.pages:

            text = page.extract_text()

            if text:
                pdf_text += text

        st.sidebar.success(
            "PDF Loaded Successfully"
        )

    except Exception as e:

        st.sidebar.error(str(e))

# =====================================
# ROUTER
# =====================================

def route(question):

    q = question.lower()

    web_keywords = [
        "latest",
        "today",
        "current",
        "news",
        "recent",
        "weather",
        "stock",
        "live"
    ]

    if any(
        keyword in q
        for keyword in web_keywords
    ):
        return "web"

    if uploaded_file:
        return "rag"

    return "llm"

# =====================================
# UI
# =====================================

# =====================================
# UI
# =====================================

st.title("🤖 AskNeesh")

# Initialize session state FIRST
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome Screen
if len(st.session_state.messages) == 0:

    st.markdown("""
    <div style="
    text-align:center;
    padding-top:40px;
    ">

    <h1 style="
    font-size:72px;
    font-weight:800;
    color:#8cbcff;
    margin-bottom:10px;
    ">
    Hi Jamis! 👋
    </h1>

    <h2 style="
    color:#d8d8d8;
    font-weight:500;
    margin-bottom:40px;
    ">
    How may I help you today?
    </h2>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
    max-width:850px;
    margin:auto;
    padding:30px;
    background:#16243d;
    border-radius:25px;
    border:1px solid rgba(255,255,255,.08);
    color:white;
    ">

    <h2>AI Assistant Capabilities</h2>

    🌐 Real-Time Web Search<br><br>

    📄 PDF Analysis<br><br>

    🧠 Context Memory<br><br>

    📝 Summarization<br><br>

    💻 Code Generation<br><br>

    📚 RAG Retrieval

    </div>
    """, unsafe_allow_html=True)

# Show Chat History
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat Input
question = st.chat_input(
    "Ask anything..."
)
# =====================================
# MAIN CHAT
# =====================================

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.write(question)

    mode = route(question)

    # ==========================
    # WEB MODE
    # ==========================

    if mode == "web":

        web_data = web_search(question)

        prompt = f"""
Use the following web search results.

WEB RESULTS:

{web_data}

QUESTION:

{question}
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    # ==========================
    # PDF MODE
    # ==========================

    elif mode == "rag":

        prompt = f"""
Answer ONLY from the document.

DOCUMENT:

{pdf_text[:12000]}

QUESTION:

{question}

If the answer is not found,
reply exactly:

Information not found in document.
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    # ==========================
    # NORMAL CHAT MODE
    # ==========================

    else:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages
        )

    answer = response.choices[0].message.content

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.toast(
    f"Mode: {mode.upper()}"
)

    with st.chat_message("assistant"):

        st.write(answer)