import streamlit as st
from sentiment_analyser import res

# ✅ Clean function (robust version)
import re
def clean_llm_output(text: str) -> str:
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()

st.set_page_config(page_title="AI Support Agent", layout="wide")

st.title("🤖 AI Customer Support Agent")
st.write("Analyze customer reviews and generate support responses")

# Input box
review = st.text_area("Enter customer review:", height=150)

if st.button("Analyze Review"):

    if review.strip() == "":
        st.warning("Please enter a review")
    else:
        with st.spinner("Analyzing..."):
            result = res.invoke({"review": review})

        # ✅ Clean response
        raw_response = result.get("response", "")
        cleaned_response = clean_llm_output(raw_response)

        # Layout
        col1, col2 = st.columns(2)

        # 📊 LEFT: Analysis
        with col1:
            st.subheader("Analysis")

            sentiment = result.get("sentiment", "N/A")
            st.write(f"**Sentiment:** {sentiment}")

            diagnosis = result.get("diagnosis")

            if diagnosis:
                st.write(f"**Issue Type:** {diagnosis.get('issue_type')}")
                st.write(f"**Tone:** {diagnosis.get('tone')}")
                st.write(f"**Urgency:** {diagnosis.get('urgency')}")

                # 🔥 Priority indicator
                urgency = diagnosis.get("urgency")
                if urgency == "critical":
                    st.error("🚨 Critical Issue Detected")
                elif urgency == "high":
                    st.warning("⚠️ High Priority")

            else:
                st.info("No issue diagnosis needed (positive feedback)")

        # 💬 RIGHT: Response
        with col2:
            st.subheader("💬 AI Response")

            if cleaned_response:
                st.success(cleaned_response)
            else:
                st.warning("No response generated")