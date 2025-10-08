import json
import streamlit as st
from utils import extract_text_from_file
from options_and_defaults import (DEFAULTS,
                                  PAPER_TYPES,
                                  EDUCATION_LEVELS,
                                  CITATION_STYLES,
                                  TONES,
                                  REQUIRED_SOURCE_TYPES,
                                  RECENCY_OPTIONS, GRADING_HARSHNESS)

# initialize session state with defaults
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

st.title("📝 Paper Builder")
st.divider()

# input interface

st.header("✍️ Core Paper Details")
# Core Paper Details
paper_type = st.selectbox(
    "Paper Type",
    options=PAPER_TYPES,
    help="Choose the type of paper you need.",
    key="paper_type",
)

education_level = st.selectbox(
    "Education Level",
    options=EDUCATION_LEVELS,
    key="education_level",
)

word_count = st.number_input(
    "Word Count",
    min_value=250,
    step=50,
    help="Enter word count or page count depending on the unit.",
    key="word_count",
)
st.divider()
st.header("✍️ Paper Content")
# Paper Content
assignment_prompt = st.text_area(
    "Topic / Prompt (paste assignment here)",
    height=160,
    help="Enter the prompt for the assignment here.",
    key="assignment_prompt",
)

thesis_statement = st.text_input(
    "Thesis Statement (optional)",
    placeholder="Leave blank to generate one later",
    help="User Defined Thesis Statement (optional)",
    key="thesis_statement",
)

subject_field = st.text_input(
    label="Subject / Field",
    value=st.session_state.subject_field,
    placeholder="e.g., Developmental Psychology, Quantum Computing",
    key="subject_field",
)

stance = st.text_input(
    label="Stance",
    value=st.session_state.stance,
    placeholder="e.g I want to make the case that it is ethical to install spyware for national security",
    key="stance",
)

key_points_text = st.text_area(
    label="Key Points to Include (optional, one per line)",
    value=st.session_state.key_points_text,
    height=140,
    key="key_points_text",
)

st.divider()

# formatting and styling
st.header("📚 Formatting & Style")
citation_style = st.selectbox(
    "Citation Style",
    options=CITATION_STYLES,
    key="citation_style",
)

tone_of_voice = st.selectbox(
    "Tone of Voice",
    options=TONES,
    key="tone_of_voice",
)
st.divider()

# source requirements
st.header("🔎 Source Requirements")

uploaded_sources = st.file_uploader(
    "Upload Sources (.pdf, .docx, .txt, etc.)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True,
    key="uploaded_sources",
    help="Attach required readings or materials to incorporate."
)

number_of_sources = st.number_input(
    "Number of Sources (minimum)",
    min_value=0,
    step=1,
    key="number_of_sources",
)

required_source_types = st.multiselect(
    "Required Source Types (choose all that apply)",
    options=REQUIRED_SOURCE_TYPES,
    key="required_source_types")

recency_of_sources = st.selectbox(
    "Recency of Sources",
    options=RECENCY_OPTIONS,
    key="recency_of_sources",)

st.divider()
st.header("Grading")
if not "rubric_type" in st.session_state:
    st.session_state["rubric_type"] = "text"
rubric_type = st.selectbox(
    label="Rubric Type",
    options=["text", "pdf", "docx"],
    key="rubric_type",
)

match rubric_type:
    case "text":
        grading_rubric = st.text_input(
            label="Grading Rubric",
            key="grading_rubric",
            placeholder="Grading Rubric",
        )
    case _ :
        grading_rubric_file = st.file_uploader(
            label="Grading Rubric",
        )
        grading_rubric = extract_text_from_file(grading_rubric_file)
        st.session_state["grading_rubric"] = grading_rubric

grading_harshness = st.selectbox(
    label="Grading Harshness",
    options=GRADING_HARSHNESS,
    key="grading_harshness",
)



# ---------------------------------
# 📎 User-Provided Materials
# ---------------------------------
# st.header("📎 User-Provided Materials")
#
# uploaded = st.file_uploader(
#     "Upload Sources (.pdf, .docx, .txt, etc.)",
#     type=["pdf", "docx", "txt"],
#     accept_multiple_files=True,
#     help="Attach required readings or materials to incorporate."
# )
# # Replace stored uploads only when user changes something
# if uploaded is not None and len(uploaded) > 0:
#     st.session_state.uploaded_sources = uploaded
#
# st.session_state.grading_rubric = st.text_area(
#     "Grading Rubric / Instructions (paste text)",
#     value=st.session_state.grading_rubric,
#     height=160
# )
#
# st.divider()

# # ---------------------------------
# # Preview + Export
# # ---------------------------------
# st.subheader("Preview: Current Paper Data")
#
# paper_data = {
#     "paper_type": st.session_state.paper_type,
#     "education_level": st.session_state.education_level,
#     "word_count": int(st.session_state.word_count),
#     "subject_field": st.session_state.subject_field,
#     "assignment_prompt": st.session_state.assignment_prompt,
#     "thesis_statement": st.session_state.thesis_statement or None,
#     "stance": st.session_state.stance or None,
#     "key_points": key_points_list if key_points_list else None,
#     "citation_style": st.session_state.citation_style,
#     "tone_of_voice": st.session_state.tone_of_voice,
#     "number_of_sources": int(st.session_state.number_of_sources) if st.session_state.number_of_sources else 0,
#     "required_source_types": st.session_state.required_source_types if st.session_state.required_source_types else [],
#     "recency_of_sources": st.session_state.recency_of_sources,
#     # For uploads, store filenames (you can persist bytes to disk/db as needed)
#     "uploaded_sources": [f.name for f in st.session_state.uploaded_sources] if st.session_state.uploaded_sources else [],
#     "grading_rubric": st.session_state.grading_rubric or "",
# }
#
# st.json(paper_data, expanded=False)
#
# st.download_button(
#     label="Download as JSON",
#     data=json.dumps(paper_data, indent=2),
#     file_name="paper_data.json",
#     mime="application/json",
# )
#
# st.success("All inputs are stored in session state. You can navigate or tweak values freely.")

