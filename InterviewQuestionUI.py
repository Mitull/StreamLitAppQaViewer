import streamlit as st

st.set_page_config(page_title="Interview Q&A Viewer", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .question-box {
        background-color: #E3F2FD;
        border-left: 4px solid #1976D2;
        border-radius: 8px;
        padding: 15px;
        margin: 15px 0;
        font-size: 16px;
        color: #0D47A1;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .answer-box {
        background-color: #F1F8E9;
        border-left: 4px solid #388E3C;
        border-radius: 8px;
        padding: 15px;
        margin: 15px 0;
        font-size: 15px;
        color: #1B5E20;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("📂 File Selection")
    uploaded_files = st.file_uploader(
        "Upload one or more text files",
        type=["txt"],
        accept_multiple_files=True
    )
    st.markdown("---")
    st.info("Collapse this sidebar for a wider view →")

st.title("💬 Interview Q&A Explorer")

# Utility
def is_code_line(line: str) -> bool:
    code_keywords = [
        "using ", "namespace", "class ", "public ", "private ",
        "static ", "void ", "int ", "string ", "{", "}", ";"
    ]
    return any(line.strip().startswith(kw) for kw in code_keywords)

def render_block(text: str):
    """Render text or code block"""
    if is_code_line(text):
        st.code(text, language="csharp")
    else:
        st.markdown(text)

def display_qa(question, answer):
    if question.strip().lower().startswith("no transcript"):
        st.warning("⚠️ No valid question provided in this section.")
    else:
        st.markdown(f'<div class="question-box">❓ {question}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="answer-box">✅ {answer}</div>', unsafe_allow_html=True)

# Main
if uploaded_files:
    for file in uploaded_files:
        st.subheader(f"📄 {file.name}")
        content = file.read().decode("utf-8")
        lines = content.splitlines()

        question, answer = None, None
        rendered_any = False

        for line in lines:
            # Skip interviewer chatter (timestamps)
            if line.strip().startswith("[") and "]" in line:
                continue

            if line.strip().startswith("💬 **Question**") or line.strip().startswith("💬 **Summarized question**"):
                if question and answer:
                    display_qa(question, answer if answer.strip() else "No answer recorded.")
                    rendered_any = True
                # Extract text after colon
                question = line.split(":", 1)[-1].strip()
                answer = ""
            elif line.strip().startswith("⭐️ **Answer**"):
                answer = line.split(":", 1)[-1].strip()
            else:
                if answer is not None:
                    answer += "\n" + line.strip()
                else:
                    # Render raw text/code if not inside Q&A
                    render_block(line)
                    rendered_any = True

        if question:
            display_qa(question, answer if answer.strip() else "No answer recorded.")
            rendered_any = True

        if not rendered_any:
            st.info("No Q&A markers found, showing raw file content:")
            st.text(content)
else:
    st.info("Upload text files from the sidebar to view Q&A.")