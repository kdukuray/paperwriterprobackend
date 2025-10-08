from agent import agent
from pprint import pprint

assignment_prompt = """In recent years, artificial intelligence (AI) has become increasingly integrated into higher education—from personalized learning platforms to automated grading systems. Some argue that AI enhances learning by making education more efficient, accessible, and tailored to individual needs. Others argue that it undermines critical thinking, widens inequality, and diminishes the role of human educators. Write an argumentative essay in which you take a clear stance on whether AI should play a central role in college-level education. Support your position with evidence, address counterarguments, and explain the broader implications for students, educators, and society."""
thesis_statement = "While artificial intelligence offers useful tools for efficiency, it should not play a central role in college-level education because it risks undermining students’ critical thinking skills, widening educational inequalities, and diminishing the essential human connection between teachers and learners."
subject_field = "Philosophy / Ethics"
key_points_text = "Relying too heavily on AI tools discourages students from developing their own critical thinking and problem-solving skills, which are the core purpose of higher education. AI in education often benefits students with better access to technology, which can widen the achievement gap between wealthy and less-privileged students. The role of professors and peers in discussion, mentorship, and collaboration cannot be replaced by machines, since meaningful learning depends on human interaction"
rubric_text = open("rubric.txt").read()
payload = {
    # core paper details
    "paper_type": "Argumentative Essay",
    "education_level": "Undergraduate",
    "word_count": 300,
    # paper content
    "assignment_prompt": assignment_prompt,
    "thesis_statement": thesis_statement,
    "subject_field": subject_field,
    "stance": "",
    "key_points_text": key_points_text,
    # formatting and style
    "citation_style": "APA 7th Edition",
    "tones": "Formal / Academic",
    # sources
    "required_source_types": ["Peer-Reviewed Journal Articles", "Credible News Publications"],
    "recency_requirements": "Within the last 5 years",
}

rubric = {
    "grading_rubric": rubric_text,
    "grading_harshness": "moderate",
}


end_state = agent.invoke({"payload": payload, "rubric": rubric})
pprint(end_state["research_questions"])
print("--------")
pprint(end_state["answered_questions"])