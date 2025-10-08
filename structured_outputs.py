from typing import List, Optional, Literal
from pydantic import BaseModel, Field


SourceType = Literal[
    "Peer-Reviewed Journal",
    "Book",
    "Book Chapter",
    "Government Report",
    "White Paper",
    "Conference Proceedings",
    "Dissertation/Thesis",
    "Technical Report",
    "Credible News Source",
    "Organization Report",
    "Preprint",
    "Credible Website",
]


class SnippetSourceMetadata(BaseModel):
    authors: List[str] = Field(
        ...,
        description=(
            "REQUIRED. Array of author strings in 'Last, F. M.' format. "
            "If ≤3 authors, include all; if >3, list first 3 then 'et al.'; "
            "organizational authors allowed (e.g., ['World Health Organization'])."
        ),
    )
    year: int = Field(
        ...,
        description=(
            "REQUIRED. Four-digit publication year. Use 9999 for 'in press' "
            "and note that in the title."
        ),
    )
    title: str = Field(
        ...,
        description=(
            "REQUIRED. Full title of article/book/chapter/report in sentence case; "
            "include subtitle after a colon if present."
        ),
    )
    publication: str = Field(
        ...,
        description=(
            "REQUIRED. Journal name (no abbreviations), publisher (for books), "
            "organization/agency (for reports), or conference name (for proceedings)."
        ),
    )
    volume: Optional[str] = Field(
        None,
        description="OPTIONAL (null if N/A). Volume number as string, typically for journals.",
    )
    issue: Optional[str] = Field(
        None,
        description="OPTIONAL (null if N/A). Issue number as string, when applicable.",
    )
    pages: Optional[str] = Field(
        None,
        description=(
            "OPTIONAL (null if N/A). Page range 'start-end' (e.g., '234-256'). "
            "For chapters: chapter page range. For books: total pages or null."
        ),
    )
    doi: Optional[str] = Field(
        None,
        description=(
            "PREFERRED WHEN AVAILABLE (null otherwise). DOI string WITHOUT the "
            "'https://doi.org/' prefix (e.g., '10.1037/rev0000123'). "
            "Prefer DOI over URL if both exist."
        ),
    )
    url: Optional[str] = Field(
        None,
        description=(
            "USE ONLY IF NO DOI (null otherwise). Direct link to the content "
            "(not a search page)."
        ),
    )
    type: SourceType = Field(
        ...,
        description=(
            "REQUIRED. One of the approved source types; choose the closest match."
        ),
    )


class AnswerSnippet(BaseModel):
    snippet_text: str = Field(
        ...,
        description=(
            "REQUIRED. 1–4 sentences: direct quote or minimally paraphrased, "
            "self-contained, specific, verifiable, precise. Prefer direct quotes "
            "for stats/definitions/key claims."
        ),
    )
    snippet_source_metadata: SnippetSourceMetadata = Field(
        ...,
        description=(
            "REQUIRED. Complete metadata sufficient to build any citation format."
        ),
    )
    relevance_score: float = Field(
        ...,
        ge=0.0,
        le=10.0,
        description=(
            "REQUIRED. Float 0.0–10.0 indicating directness of answer. "
            "Include only snippets with score ≥ 6.0 (per operating rules)."
        ),
    )
    key_points: List[str] = Field(
        ...,
        description=(
            "REQUIRED. 1–3 atomic facts/claims directly from the source; "
            "more granular than snippet_text; no inference."
        ),
    )
    limitations: Optional[str] = Field(
        None,
        description=(
            "OPTIONAL (null if none). Specific methodological limits/caveats "
            "(e.g., small N, non-representative sample, measurement issues, "
            "scope constraints, cross-sectional design)."
        ),
    )
    counterevidence_notes: Optional[str] = Field(
        None,
        description=(
            "OPTIONAL (null if none). Brief note on conflicting findings, "
            "alternative explanations, or debates; avoid false balance."
        ),
    )


Confidence = Literal["HIGH", "MEDIUM", "LOW"]


class QuestionAnswerSynthesis(BaseModel):
    id: Optional[int] = Field(
        ...,
        description="Unique identifier for this synthesis entry."
    )
    question_answered: str = Field(
        ...,
        description="REQUIRED. The original research question received as input.",
    )
    answer_snippets: List[AnswerSnippet] = Field(
        ...,
        description=(
            "REQUIRED (can be empty array when no verifiable evidence). "
            "Aim for 3–5 high-quality snippets; fewer is acceptable if evidence is limited."
        ),
    )
    synthesis_summary: str = Field(
        ...,
        description=(
            "REQUIRED. 3–5 sentence integrated answer: directly addresses the "
            "question, synthesizes across snippets, notes consensus/disagreement, "
            "indicates confidence. MUST be entirely grounded in answer_snippets."
        ),
    )
    overall_confidence: Confidence = Field(
        ...,
        description=(
            "REQUIRED. HIGH/MEDIUM/LOW based on number/quality of snippets, "
            "methodological rigor, consensus, and completeness."
        ),
    )
    evidence_consensus: Confidence = Field(
        ...,
        description=(
            "REQUIRED. HIGH/MEDIUM/LOW describing agreement across sources "
            "and consistency of findings."
        ),
    )
    gaps: List[str] = Field(
        default_factory=list,
        description=(
            "REQUIRED (can be empty). Specific missing information or unanswered aspects; "
            "use [] if comprehensively answered."
        ),
    )
    related_questions: List[str] = Field(
        default_factory=list,
        description=(
            "REQUIRED (typically 2–4; can be empty). Natural follow-ups emerging "
            "from the findings; specific, actionable research questions."
        ),
    )

class PayloadSchema(BaseModel):
    # Core paper details
    paper_type: str = Field(..., description="Type of the paper to write, e.g., Argumentative Essay, Persuasive Essay, etc.")
    education_level: str = Field(..., description="The academic level the paper is written for, e.g., High School, Undergraduate, Graduate")
    word_count: int = Field(..., description="Number of words that should be in the paper")
    # Paper content
    assignment_prompt: str = Field(..., description="The main prompt or question that the essay is responding to")
    thesis_statement: Optional[str] = Field(..., description="The central thesis statement of the paper")
    subject_field: Optional[str] = Field(..., description="The academic subject or field the paper belongs to")
    stance: Optional[str] = Field(...,description="Optional: The stance or position taken in the paper (affirmative/negative/etc.)")
    key_points_text: Optional[str] = Field(..., description="Raw text of key points or arguments that should be included in the paper")
    # Formatting and style
    citation_style: str = Field(..., description="The citation style to use, e.g., APA 7th Edition, MLA, Chicago")
    tones: str = Field(..., description="Tone of voice for the essay, e.g., Formal / Academic, Persuasive, Neutral")
    # Sources
    required_source_types: Optional[list[str]] = Field(..., description="List of source types required, e.g., Peer-reviewed journals, Books, News publications")
    recency_requirements: Optional[str] = Field(..., description="Requirements for how recent the sources should be, e.g., 'Within the last 5 years'")


class Rubric(BaseModel):
    grading_rubric: Optional[str] = Field(..., description="The full grading rubric text used to evaluate the paper")
    grading_harshness: str = Field(..., description="The strictness level of grading, e.g., lenient, moderate, harsh")


class RubricItem(BaseModel):
    id: str = Field(..., description="Stable slug identifier, e.g., <category-kebab>.<short-key>")
    metric: str = Field(..., description="Concise label of the requirement or criterion")
    acceptance_criteria: str = Field(..., description="Exact, checkable condition(s) for satisfying this criterion")
    check: bool = Field(False, description="Indicates whether this criterion has been covered or not")


class RubricCategory(BaseModel):
    name: str = Field(..., description="Name of the rubric category, e.g., Thesis & Argument")
    points: int = Field(..., description="Maximum points assigned to this category")
    items: list[RubricItem] = Field(..., description="List of individual criteria under this category")


class RubricChecklist(BaseModel):
    rubric_title: str = Field(..., description="The title of the rubric, e.g., Argumentative Essay Grading Rubric")
    total_points: int = Field(..., description="Total possible points for the rubric")
    categories: list[RubricCategory] = Field(..., description="List of rubric categories with their criteria")

class QuestionsList(BaseModel):
    questions: list[str] = Field(..., description="")


#
from typing import List, Optional
from pydantic import BaseModel, Field


class Subsection(BaseModel):
    id: str = Field(..., description="Subsection number (e.g., '1.1', '1.2', '2.1').")
    title: str = Field(..., description="Subsection title.")
    purpose: str = Field(..., description="Brief explanation of what this subsection accomplishes.")
    target_words: int = Field(..., description="Estimated word count for this subsection.")
    thesis_support: str = Field(..., description="How this subsection helps prove the main thesis.")
    supporting_question_ids: List[int] = Field(
        default_factory=list,
        description="IDs of research questions to use as evidence.",
    )
    argument_points: List[Optional[str]] = Field(
        default_factory=list,
        description="Specific claims/findings with source attribution (items may be null if not applicable).",
    )
    counterarguments_to_address: List[Optional[str]] = Field(
        default_factory=list,
        description="Potential counterarguments to acknowledge/refute (items may be null if not applicable).",
    )
    rubric_alignment: str = Field(..., description="Which rubric criteria this subsection addresses.")
    transition_guidance: str = Field(
        ...,
        description="How to conclude this subsection and bridge to the next one.",
    )
    text_content: Optional[str] = Field(
        None,
        description=(
            "OPTIONAL. The drafted text for this subsection, including integrated citations and transitions. "
            "Can be None until the writing stage."
        ),
    )


class ContentGuidance(BaseModel):
    key_themes: List[str] = Field(
        default_factory=list,
        description="High-level narrative themes for the section.",
    )
    required_elements: List[str] = Field(
        default_factory=list,
        description="Mandatory components that must appear in the section.",
    )


class Section(BaseModel):
    id: str = Field(..., description="Section number starting from '1' (e.g., '1', '2').")
    title: str = Field(..., description="Section title.")
    purpose: str = Field(..., description="1–2 sentences on what this section accomplishes.")
    target_words: int = Field(..., description="Estimated word count for the entire section.")
    thesis_support: str = Field(..., description="How this section directly supports the main thesis.")
    content_guidance: ContentGuidance = Field(
        ..., description="Guidance on themes and required elements for the section."
    )
    subsections: List[Subsection] = Field(
        default_factory=list,
        description="Ordered list of subsections within this section.",
    )


class PaperStructure(BaseModel):
    title: str = Field(..., description="Compelling paper title reflecting scope and thesis.")
    abstract_guidance: str = Field(
        ...,
        description="2–4 sentences describing what the abstract should cover.",
    )
    sections: List[Section] = Field(..., description="Ordered list of sections.")


class SubsectionTextContent(BaseModel):
    subsection_text_content: str = Field(
        ...,
        description=(
            "The complete generated text content for a subsection. "
            "Includes paragraph-level structure, citations, and transitions. "
            "Supports minimal HTML tags (e.g., <br/>) for paragraph separation."
        ),
    )


class Refinement(BaseModel):
    id: str = Field(..., description="Subsection ID (e.g., '2.1').")
    operation: Literal["edit", "delete"] = Field(
        ..., description="Operation to perform. MUST be either 'edit' or 'delete'."
    )
    description: str = Field(
        ...,
        description=(
            "Extremely detailed edit instructions describing what needs to change, "
            "why, and how it improves flow, argumentation, or quality."
        ),
    )
    referenced_subsection_ids: List[str] = Field(
        default_factory=list,
        description="IDs of other subsections referenced in the description (empty if none).",
    )

class EditedSubsectionText(BaseModel):
    edited_subsection_text: str = Field(
        ...,
        description=(
            "The complete, revised subsection text as a single string. "
            "Paragraphs should be separated by '<br/><br/>'. "
            "All edits have been applied, transitions are smooth, and the text adheres to all quality standards."
        ),
    )