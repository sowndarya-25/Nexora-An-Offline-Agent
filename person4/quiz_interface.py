import streamlit as st


def show_quiz_interface():

    st.title("NEXORA - Programming Quiz")

    st.write("Test your Python programming knowledge!")

    questions = [
        {
            "question": "1. Which keyword is used to define a function in Python?",
            "options": ["function", "def", "fun", "define"],
            "answer": "def"
        },
        {
            "question": "2. Which function displays output in Python?",
            "options": ["input()", "print()", "display()", "show()"],
            "answer": "print()"
        },
        {
            "question": "3. Which loop is used to iterate over a sequence?",
            "options": ["if", "else", "for", "switch"],
            "answer": "for"
        },
        {
            "question": "4. Which data type stores True or False?",
            "options": ["int", "str", "float", "bool"],
            "answer": "bool"
        },
        {
            "question": "5. Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "--"],
            "answer": "#"
        }
    ]

    with st.form("python_quiz"):

        user_answers = []

        for index, question in enumerate(questions):

            st.subheader(question["question"])

            answer = st.radio(
                "Select your answer:",
                question["options"],
                key=f"question_{index}",
                index=None
            )

            user_answers.append(answer)

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:

        score = 0

        st.divider()
        st.subheader("Quiz Results")

        for index, question in enumerate(questions):

            if user_answers[index] == question["answer"]:

                score += 1
                st.success(
                    f"Question {index + 1}: Correct!"
                )

            else:

                st.error(
                    f"Question {index + 1}: Incorrect. "
                    f"Correct answer: {question['answer']}"
                )

        st.metric("Your Score", f"{score}/5")

        percentage = (score / len(questions)) * 100

        if percentage >= 80:
            st.balloons()
            st.success("Excellent! You have great Python knowledge.")

        elif percentage >= 50:
            st.info("Good job! Keep practising.")

        else:
            st.warning("Keep learning. You can improve!")


