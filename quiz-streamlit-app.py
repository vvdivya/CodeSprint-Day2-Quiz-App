import streamlit as st

st.title("🎯 Python Quiz Application")

questions = [
    {
        "question": "What is Python?",
        "options": ["Snake", "Programming Language", "Car", "Animal"],
        "answer": "Programming Language"
    },
    {
        "question": "Which keyword defines a function?",
        "options": ["def", "function", "fun", "define"],
        "answer": "def"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "Hash symbol (#)", "**", "--"],
        "answer": "Hash symbol (#)"
    }
]

score = 0
user_answers = []

st.write("Answer the following questions:")

for i, q in enumerate(questions):
    st.subheader(f"Q{i+1}. {q['question']}")
    answer = st.radio(
        "Choose your answer:",
        q["options"],
        key=f"question_{i}"
    )
    user_answers.append(answer)

if st.button("Submit Quiz", key="submit_button"):
    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            score += 1

    percentage = (score / len(questions)) * 100

    st.success(f"Your Score: {score} / {len(questions)}")
    st.info(f"Percentage: {percentage:.2f}%")

    if score == len(questions):
        st.balloons()