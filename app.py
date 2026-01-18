import json
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

st.set_page_config(page_title="AI Text Insights", page_icon="🧠")
st.title("🧠 AI Text Insights App")
st.write("Paste any text below and get an AI summary + key points.")

text = st.text_area("Enter text", height=200, placeholder="Paste text here...")

col1, col2 = st.columns(2)
with col1:
    do_summary = st.checkbox("Summary", value=True)
with col2:
    do_keypoints = st.checkbox("Key points", value=True)

def extract_json(text_response: str) -> dict:
    """
    Tries to parse JSON. If the model returns extra text around JSON,
    this extracts the first JSON object it finds.
    """
    text_response = text_response.strip()

    # First attempt: direct parse
    try:
        return json.loads(text_response)
    except json.JSONDecodeError:
        pass

    # Fallback: extract the first {...} block
    start = text_response.find("{")
    end = text_response.rfind("}")
    if start != -1 and end != -1 and end > start:
        candidate = text_response[start:end + 1]
        return json.loads(candidate)

    raise ValueError("No valid JSON found in model response.")

if st.button("Analyze with AI"):
    if not text.strip():
        st.warning("Please paste some text first.")
    else:
        with st.spinner("Thinking..."):
            instruction_parts = []
            if do_summary:
                instruction_parts.append('Return a "summary" (2–3 sentences).')
            if do_keypoints:
                instruction_parts.append('Return "key_points" (3–5 short bullets).')

            if not instruction_parts:
                instruction_parts.append('Return a "summary" (2–3 sentences).')

            instruction = " ".join(instruction_parts)

            prompt = (
                "Analyze the text and return ONLY valid JSON (no extra text).\n\n"
                "JSON schema:\n"
                '{\n'
                '  "summary": "2–3 sentence summary",\n'
                '  "key_points": ["point 1", "point 2", "point 3"]\n'
                '}\n\n'
                f"Requirements: {instruction}\n\n"
                f"TEXT:\n{text}"
            )

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You output ONLY valid JSON. No prose, no markdown."},
                    {"role": "user", "content": prompt},
                ],
            )

            content = response.choices[0].message.content
            try:
                data = extract_json(content)
            except Exception as e:
                st.error(f"Could not parse JSON from the model. Error: {e}")
                st.code(content)
                st.stop()

        # Render cleanly
        st.success("Done!")

        if do_summary and "summary" in data:
            st.subheader("Summary")
            st.write(data["summary"])

        if do_keypoints and "key_points" in data:
            st.subheader("Key Points")
            for point in data["key_points"]:
                st.write(f"- {point}")
