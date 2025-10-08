# Options Enums as Constants
PAPER_TYPES = [
    "Argumentative Essay",
    "Persuasive Essay",
    "Expository Essay",
    "Narrative Essay",
    "Descriptive Essay",
    "Compare and Contrast Essay",
    "Cause and Effect Essay",
    "Research Paper",
    "Literature Review",
    "Case Study",
    "Lab Report",
    "Book Review / Movie Analysis",
    "Annotated Bibliography",
    "Personal Statement / Application Essay",
    "Thesis / Dissertation",
    "Speech / Presentation Script",
]

EDUCATION_LEVELS = [
    "High School",
    "Undergraduate (Freshman/Sophomore)",
    "Undergraduate (Junior/Senior)",
    "Graduate (Master's)",
    "Doctoral (Ph.D.)",
    "Professional / Business",
]

CITATION_STYLES = [
    "APA 7th Edition",
    "MLA 9th Edition",
    "Chicago (Author-Date)",
    "Chicago (Notes and Bibliography)",
    "Turabian",
    "Harvard",
    "IEEE",
    "AMA (American Medical Association)",
]

TONES = [
    "Formal / Academic",
    "Informative / Objective",
    "Persuasive / Confident",
    "Analytical / Critical",
    "Personal / Reflective",
]

STANCE_OPTIONS = ["For", "Against", "Neutral / Balanced View"]

REQUIRED_SOURCE_TYPES = [
    "Peer-Reviewed Journal Articles",
    "Books / Book Chapters",
    "Credible News Publications",
    "Government / Official Reports",
    "Reputable Websites (.edu, .gov, .org)",
    "General Internet Data"
]

RECENCY_OPTIONS = [
    "Any Time",
    "Within the last 2 years",
    "Within the last 5 years",
    "Within the last 10 years",
]

GRADING_HARSHNESS = [
    "very_lenient",     # Rarely deducts points
    "lenient",          # Tends to be forgiving
    "moderate",         # Balanced, fair grading
    "harsh",            # Strict on rules, deducts often
    "very_harsh"
]


# defaults and initializing session state
DEFAULTS = {
    # Core Paper Details
    "paper_type": PAPER_TYPES[0] if PAPER_TYPES else "",
    "education_level": EDUCATION_LEVELS[0] if EDUCATION_LEVELS else "",
    "word_count": 250,

    # Paper Content
    "assignment_prompt": "",
    "thesis_statement": "",
    "subject_field": "",
    "stance": "",               # empty means "not chosen" (optional)
    "key_points_text": "",      # raw textarea; we'll also keep a derived list


    # Formatting & Style
    "citation_style": CITATION_STYLES[0] if CITATION_STYLES else "",
    "tone_of_voice": TONES[0] if TONES else "",

    # Source Requirements Materials
    "uploaded_sources": [],  # list[UploadedFile]; empty by default
    "number_of_sources": 0,
    "required_source_types": [],  # multiselect
    "recency_of_sources": RECENCY_OPTIONS[0] if RECENCY_OPTIONS else "",

    # Grading
    "grading_rubric": "",
    "grading_harshness": GRADING_HARSHNESS[0] if GRADING_HARSHNESS else "",
}
