import streamlit as st

st.set_page_config(
    page_title="HR Behavioral Interview Assessment",
    page_icon="📋",
    layout="centered"
)

st.title("HR Behavioral Interview Assessment")

st.write(
    "Please answer all behavioral-based HR interview questions below and click Submit."
)

questions = [
    {
        "question": "What is commonly referred to as behaviour in the workplace?",
        "options": [
            "Being loyal",
            "Being obedient",
            "Attitude",
            "Technical skill"
        ],
        "answer": "Attitude"
    },
    {
        "question": "When facing a conflict with a colleague, what is the most professional approach?",
        "options": [
            "Ignore the issue",
            "Discuss the matter respectfully",
            "Complain to others",
            "Avoid working with them"
        ],
        "answer": "Discuss the matter respectfully"
    },
    {
        "question": "Which quality demonstrates strong teamwork?",
        "options": [
            "Taking all credit for success",
            "Collaborating and supporting team members",
            "Working independently at all times",
            "Avoiding feedback"
        ],
        "answer": "Collaborating and supporting team members"
    },
    {
        "question": "How should an employee respond to constructive feedback?",
        "options": [
            "Become defensive",
            "Ignore the feedback",
            "Accept it and work on improvement",
            "Argue with the manager"
        ],
        "answer": "Accept it and work on improvement"
    },
    {
        "question": "What is the best way to manage workplace stress?",
        "options": [
            "Miss deadlines",
            "Communicate concerns and prioritize tasks",
            "Blame colleagues",
            "Avoid responsibilities"
        ],
        "answer": "Communicate concerns and prioritize tasks"
    },
    {
        "question": "Which behavior reflects accountability?",
        "options": [
            "Making excuses for mistakes",
            "Taking responsibility for actions",
            "Blaming team members",
            "Ignoring problems"
        ],
        "answer": "Taking responsibility for actions"
    },
    {
        "question": "What does professionalism primarily involve?",
        "options": [
            "Respect, integrity, and responsibility",
            "Working only when supervised",
            "Avoiding communication",
            "Competing with colleagues"
        ],
        "answer": "Respect, integrity, and responsibility"
    }
]

with st.form("hr_assessment_form"):

    user_answers = {}

    for i, q in enumerate(questions):
        user_answers[i] = st.radio(
            f"Q{i+1}. {q['question']}",
            q["options"],
            index=None,
            key=f"q_{i}"
        )

    submitted = st.form_submit_button("Submit Assessment")

if submitted:

    unanswered_questions = []

    for i, answer in user_answers.items():
        if answer is None:
            unanswered_questions.append(str(i + 1))

    if unanswered_questions:
        st.error(
            f"Please answer all questions before submitting.\n\n"
            f"Unanswered Questions: {', '.join(unanswered_questions)}"
        )

    else:

        score = 0

        for i, q in enumerate(questions):
            if user_answers[i] == q["answer"]:
                score += 1

        percentage = round((score / len(questions)) * 100, 2)

        st.success("Assessment Submitted Successfully!")

        st.subheader("Assessment Result")

        st.metric("Score", f"{score}/{len(questions)}")
        st.metric("Percentage", f"{percentage}%")

        if percentage >= 80:
            st.success("Excellent behavioral competency demonstrated.")
        elif percentage >= 60:
            st.info("Good behavioral competency demonstrated.")
        else:
            st.warning("Behavioral competencies require further development.")

        st.subheader("Answer Review")

        for i, q in enumerate(questions):

            if user_answers[i] == q["answer"]:
                st.write(
                    f"✅ Q{i+1}: Correct"
                )
            else:
                st.write(
                    f"❌ Q{i+1}: Incorrect"
                )
                st.write(
                    f"**Your Answer:** {user_answers[i]}"
                )
                st.write(
                    f"**Correct Answer:** {q['answer']}"
                )

            st.divider()