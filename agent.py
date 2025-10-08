import os
from typing import Optional
import json
from langchain_core.messages import SystemMessage, HumanMessage
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph
from pydantic import  BaseModel, Field
from langgraph.constants import START, END

from structured_outputs import (QuestionAnswerSynthesis,
                                RubricChecklist,
                                PayloadSchema,
                                Rubric,
                                QuestionsList,
                                PaperStructure, SubsectionTextContent, Subsection, Refinement, EditedSubsectionText)
from system_prompts import (rubric_extractor_system_prompt,
                            research_question_generator_system_prompt,
                            answer_research_question_system_prompt, generate_paper_structure_system_prompt,
                            generate_subsection_text_system_prompt,
                            section_refinement_system_prompt, refine_subsection_system_prompt)




class AgentState(BaseModel):
    payload: PayloadSchema
    rubric: Rubric
    rubric_checklist: RubricChecklist = {}
    research_questions: list[str] = []
    answered_questions: list[QuestionAnswerSynthesis] = []
    paper_structure: PaperStructure = {}
    subsections: dict[str, Subsection] = []
    refinements: list[Refinement] = []


graph_builder = StateGraph(AgentState)

perplexity_api_key = os.environ.get("PERPLEXITY_API_KEY")
gemini_model = init_chat_model(model_provider="google_genai", model="gemini-2.5-pro")
perplexity_model = init_chat_model(model_provider="perplexity", model="sonar-pro", api_key=perplexity_api_key, max_tokens=100)

def create_rubric_checklist(state: AgentState) -> dict:
    """
    This function takes in a rubric as a string turns it into a RubricChecklist.
    Parameters:
        state(AgentState): The agent state.
    Returns:
        (dict): The rubric checklist represented as a dictionary
    :param state:
    :return:
    """
    gemini_for_rubric_checklist = gemini_model.with_structured_output(RubricChecklist)
    system_prompt = SystemMessage(content=rubric_extractor_system_prompt)
    payload = json.dumps(state.rubric.grading_rubric)
    human_prompt = HumanMessage(content=payload)
    messages = [system_prompt, human_prompt]
    rubric_checklist = gemini_for_rubric_checklist.invoke(messages)
    return {"rubric_checklist": rubric_checklist}

def generate_research_questions(state: AgentState) -> dict:
    gemini_for_research_questions = gemini_model.with_structured_output(QuestionsList)
    system_prompt = SystemMessage(content=research_question_generator_system_prompt)
    payload = {
        "paper_type": state.payload.paper_type,
        "education_level": state.payload.education_level,
        "assignment_prompt": state.payload.assignment_prompt,
        "thesis_statement": state.payload.thesis_statement if state.payload.thesis_statement else "",
        "subject_field": state.payload.subject_field,
        "stance": state.payload.stance if state.payload.stance else "",
        "key_points_text": state.payload.key_points_text if state.payload.key_points_text else "",
        "required_source_types": state.payload.required_source_types,
        "recency_requirements": state.payload.recency_requirements,
        "grading_rubric": state.rubric.grading_rubric,
        "grading_harshness": state.rubric.grading_harshness,
    }
    human_prompt = HumanMessage(content=json.dumps(payload))
    messages = [system_prompt, human_prompt]
    model_response = gemini_for_research_questions.invoke(messages)
    return {"research_questions": model_response.questions}

def answer_research_questions(state: AgentState) -> dict:
    # perplexity_for_question_answer_synthesis = perplexity_model.with_structured_output(QuestionAnswerSynthesis)
    gemini_for_question_answer_synthesis = gemini_model.with_structured_output(QuestionAnswerSynthesis)
    system_prompt = SystemMessage(content=answer_research_question_system_prompt)
    answered_questions: list[dict] = []
    for index, question in enumerate(state.research_questions):
        payload = {
            "question": question
        }
        human_prompt = HumanMessage(content=json.dumps(payload))
        messages = [system_prompt, human_prompt]
        # model_response = perplexity_for_question_answer_synthesis.invoke(messages)
        model_response = gemini_for_question_answer_synthesis.invoke(messages)
        model_response.id = index
        answered_questions.append(model_response)
    return {"answered_questions": answered_questions}

def create_paper_structure(state: AgentState) -> dict:
    ai_model_for_paper_structure = gemini_model.with_structured_output(PaperStructure)
    answered_question_summaries = [
        {
            "id": index,
            "question": answered_question.question_answered,
            "synthesis_summary": answered_question.synthesis_summary,
            "overall_confidence": answered_question.overall_confidence,
            "evidence_consensus": answered_question.evidence_consensus,
            "gaps": answered_question.gaps,
         }
        for index, answered_question in enumerate(state.answered_questions)
    ]
    payload = {
        "paper_type": state.payload.paper_type,
        "education_level": state.payload.education_level,
        "word_count": state.payload.word_count,
        "assignment_prompt": state.payload.assignment_prompt,
        "thesis_statement": state.payload.thesis_statement,
        "subject_field": state.payload.subject_field,
        "key_points_text": state.payload.key_points_text,
        "grading_rubric": state.rubric.grading_rubric,
        "answered_question_summaries": answered_question_summaries
    }
    system_prompt = SystemMessage(content=generate_paper_structure_system_prompt)
    human_prompt = HumanMessage(content=json.dumps(payload))
    messages = [system_prompt, human_prompt]
    model_response = ai_model_for_paper_structure.invoke(messages)
    return {"paper_structure": model_response}


def create_subsections(state: AgentState) -> dict:
    ai_model_for_subsection_text_content = gemini_model.with_structured_output(SubsectionTextContent)
    paper_structure = state.paper_structure.model_copy()
    subsections: dict[str, Subsection] = {}

    for section in paper_structure.sections:
        section_cumulative_text_content = ""
        section_completed_subsection_titles = []
        section_upcoming_subsection_titles = [subsection.title for subsection in section.subsections]

        for index, subsection in enumerate(section.subsections):
            section_completed_subsection_titles.append(subsection.title)
            section_upcoming_subsection_titles.remove(subsection.title)
            paper_context = {
                "paper_type": state.payload.paper_type,
                "education_level": state.payload.education_level,
                "subject_field": state.payload.subject_field,
                "citation_style": state.payload.citation_style,
                "thesis_statement": state.payload.thesis_statement,
                "grading_rubric": state.rubric.grading_rubric,
            }
            section_context = {
                "section_id": section.id,
                "section_title": section.title,
                "section_purpose": section.purpose,
                "section_thesis_support": section.thesis_support,
                "key_items": section.content_guidance.key_items,
                "required_elements": section.content_guidance.required_elements,
            }
            subsection_specification = {
                "subsection_id": subsection.id,
                "subsection_title": subsection.title,
                "subsection_purpose": subsection.purpose,
                "subsection_thesis_support": subsection.thesis_support,
                "target_words": subsection.target_words,
                "argument_points": subsection.argument_points,
                "counterarguments_to_address": subsection.counterarguments_to_address,
                "rubric_alignment": subsection.rubric_alignment,
                "transition_guidance": subsection.transition_guidance,
            }
            research_evidence = [answered_question for answered_question in state.answered_questions if answered_question.id in subsection.supporting_question_ids]
            cohesion_context = {
                "preceding_content": section_cumulative_text_content,
                "completed_subsection_titles": section_completed_subsection_titles,
                "upcoming_subsection_titles": section_upcoming_subsection_titles
            }

            payload = {
                "paper_context": paper_context,
                "section_context": section_context,
                "subsection_specification": subsection_specification,
                "research_evidence": research_evidence,
                "cohesion_context": cohesion_context,
            }
            system_prompt = SystemMessage(content=generate_subsection_text_system_prompt)
            human_prompt = HumanMessage(content=json.dumps(payload))
            messages = [system_prompt, human_prompt]
            model_response = ai_model_for_subsection_text_content.invoke(messages)
            section_cumulative_text_content += (f"[Subsection ID:{subsection.id}]\n. Title: {subsection.title}\n"
                                                + model_response.subsection_text_content)
            subsection.text_content = model_response.subsection_text_content
            subsections[subsection.id] = subsection

    return {"subsections": subsections}

def check_for_section_refinements(state: AgentState):
    ai_model_for_refinement = gemini_model.with_structured_output(Refinement)
    section_refinement = []
    for section in state.paper_structure.sections:
        payload = {
            "id": section.id,
            "title": section.title,
            "purpose": section.purpose,
            "required_elements": section.content_guidance.required_elements,
            "subsections": [
                {
                    "id": state.subsections.get(subsection.id).id,
                    "text": state.subsections.get(subsection.id).text_content,
                    "purpose": state.subsections.get(subsection.id).purpose,
                    "target_word_count": state.subsections.get(subsection.id).target_word_count,
                    "key_points_to_cover": state.subsections.get(subsection.id),
                    "rubric_alignment": state.subsections.get(section.id).rubric_alignment,
                 }
                for subsection in section.subsections
            ]
        }
        system_prompt = SystemMessage(content=section_refinement_system_prompt)
        human_prompt = HumanMessage(content=json.dumps(payload))
        messages = [system_prompt, human_prompt]
        model_response = ai_model_for_refinement.invoke(messages)
        section_refinement.append(model_response)
    return {"refinements": section_refinement}


def should_refine_section(state: AgentState) -> bool:
    if state.refinements:
        return True
    else:
        return False

graph_builder.add_node("check_for_section_refinements", check_for_section_refinements)
graph_builder.add_conditional_edges(
    "check_for_section_refinements",
    should_refine_section,
    {
        True: "refine_section",
        False: "refine_paper",
    }


)

def refine_section(state: AgentState) -> dict:
    subsections  = state.subsections.copy()
    ai_model_for_edited_subsection_text = gemini_model.with_structured_output(EditedSubsectionText)
    for refinement in state.refinements:
        subsection = subsections.get(refinement.id)
        payload = {
            "original_subsection_text": subsection.text_content,
            "subsection_context": {
                "purpose": subsection.purpose,
                "rubric_alignment": subsection.rubric_alignment,
                "thesis_support": subsection.thesis_support,
            },
            "edit_instructions": {
                "description": subsection.description,
                "referenced_subsections": [{
                    "id": subsections.get(ref_subsection.id).id,
                    "text_content": subsections.get(ref_subsection.id).text_content,
                } for ref_subsection in refinement.subsections],

            }

        }
        system_prompt = SystemMessage(content=refine_subsection_system_prompt)
        human_prompt = HumanMessage(content=json.dumps(payload))
        messages = [system_prompt, human_prompt]
        model_response = ai_model_for_edited_subsection_text.invoke(messages)
        subsections[subsection.id].text_content = model_response.edited_subsection_text

    return {"subsections": subsections, "refinements": []}



def refine_paper(state: AgentState):
    pass











graph_builder.add_node("create_rubric_checklist", create_rubric_checklist)
graph_builder.add_node("generate_research_questions", generate_research_questions)
graph_builder.add_node("answer_research_questions", answer_research_questions)

graph_builder.add_edge(START, "create_rubric_checklist")
graph_builder.add_edge("create_rubric_checklist", "generate_research_questions")
graph_builder.add_edge("generate_research_questions", "answer_research_questions")
graph_builder.add_edge("answer_research_questions", END)

agent = graph_builder.compile()

