import streamlit as st
import os
import sys
import base64

# Add project root to sys.path so we can import src.docgen
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
if project_root not in sys.path:
    sys.path.append(project_root)

# Try to import core logic
try:
    from src.docgen.core import generate_docs
except ImportError:
    st.error("Could not import `src.docgen.core`. Please run this app from the project root.")
    st.stop()

st.set_page_config(page_title="DocGen", page_icon="📝", layout="wide")

st.title("📝 Codebase Documentation Generator")
st.markdown("Scan your codebase and generate comprehensive documentation in seconds.")

# Sidebar
st.sidebar.header("Configuration")
default_path = os.getcwd()
source_path = st.sidebar.text_input("Project Root Path", value=default_path)

if st.sidebar.button("Generate Documentation"):
    if not os.path.exists(source_path):
        st.error(f"The path `{source_path}` does not exist.")
    else:
        with st.spinner("Scanning and generating..."):
            try:
                # Call the core logic
                docs = generate_docs(source_path)
                st.success("Documentation generated successfully!")

                # Create tabs for display
                tab1, tab2, tab3, tab4 = st.tabs(["README", "API Docs", "Architecture", "Onboarding"])

                with tab1:
                    st.header("README.md")
                    st.text_area("Content", docs['README.md'], height=400)
                    st.download_button("Download README.md", docs['README.md'], file_name="README.md")

                with tab2:
                    st.header("API_DOCS.md")
                    st.text_area("Content", docs['API_DOCS.md'], height=400)
                    st.download_button("Download API_DOCS.md", docs['API_DOCS.md'], file_name="API_DOCS.md")

                with tab3:
                    st.header("ARCHITECTURE.md")
                    content = docs['ARCHITECTURE.md']
                    st.text_area("Mermaid Source", content, height=200)

                    # Basic Mermaid rendering using mermaid.ink
                    if "```mermaid" in content:
                        try:
                            mermaid_code = content.split("```mermaid")[1].split("```")[0].strip()
                            mermaid_bytes = mermaid_code.encode('ascii')
                            base64_bytes = base64.b64encode(mermaid_bytes)
                            base64_string = base64_bytes.decode('ascii')
                            url = f"https://mermaid.ink/img/{base64_string}"
                            st.image(url, caption="Architecture Diagram (Rendered via mermaid.ink)")
                        except Exception as e:
                            st.warning(f"Could not render Mermaid diagram: {e}")

                    st.download_button("Download ARCHITECTURE.md", docs['ARCHITECTURE.md'], file_name="ARCHITECTURE.md")

                with tab4:
                    st.header("ONBOARDING.md")
                    st.text_area("Content", docs['ONBOARDING.md'], height=400)
                    st.download_button("Download ONBOARDING.md", docs['ONBOARDING.md'], file_name="ONBOARDING.md")

            except Exception as e:
                st.error(f"An error occurred: {e}")

st.markdown("---")
st.markdown("Built with ❤️ using Python & Streamlit.")
