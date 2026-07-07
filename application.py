import os
import streamlit as st
from dotenv import load_dotenv
from src.utils.helpers import *
from src.generator.question_generator import QuestionGenerator
load_dotenv()


def main():
    st.set_page_config(page_title="Study Buddy AI", page_icon="🎧🎧")

    st.markdown(
        """
        <style>
        :root { color-scheme: dark; }
        [data-testid="stAppViewContainer"], [data-testid="stSidebar"], .main {
            background-color: #121212 !important;
            color: #e5e7eb !important;
        }
        .sidebar-label {
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            margin-bottom: 0.65rem;
            color: #f5a623;
        }
        .stSidebar .stTextInput>div>div>input,
        .stSidebar .stSelectbox>div>div>div>div,
        .stSidebar .stNumberInput>div>div>input {
            border-radius: 0.75rem !important;
            border: 1px solid #374151 !important;
            background-color: #18181b !important;
            color: #e5e7eb !important;
            height: 3rem !important;
        }
        .stSidebar .stTextInput>div>div>input:focus,
        .stSidebar .stSelectbox>div>div>div>div:focus,
        .stSidebar .stNumberInput>div>div>input:focus {
            border-color: #f5a623 !important;
            box-shadow: 0 0 0 4px rgba(245,166,35,0.18) !important;
            outline: none !important;
        }
        .stRadio input[type="radio"] {
            accent-color: #f5a623 !important;
        }
        .stRadio label {
            color: #e5e7eb !important;
        }
        .stButton>button {
            background-color: #f5a623 !important;
            color: #121212 !important;
            border: 1px solid transparent !important;
            border-radius: 0.85rem !important;
            padding: 0.75rem 1.35rem !important;
            box-shadow: 0 14px 28px rgba(245,166,35,0.16) !important;
        }
        .stButton>button:hover {
            background-color: #d18f08 !important;
        }
        .question-card {
            background: #1e1e22;
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 12px;
            padding: 1.15rem 1.25rem;
            margin-bottom: 1rem;
            box-shadow: 0 18px 45px rgba(0,0,0,0.22);
        }
        .question-header {
            display: flex;
            align-items: center;
            gap: 0.9rem;
            margin-bottom: 0.9rem;
        }
        .question-badge {
            min-width: 2.6rem;
            min-height: 2.6rem;
            border-radius: 999px;
            background: rgba(245,166,35,0.16);
            color: #f5a623;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 0.92rem;
        }
        .question-title {
            font-size: 1rem;
            font-weight: 700;
            color: #f8fafc;
            margin: 0;
        }
        .question-body {
            color: #d1d5db;
            line-height: 1.65;
            font-size: 0.96rem;
            margin: 0.3rem 0 0;
        }
        h1 {
            color: #f8fafc !important;
            font-size: 3rem !important;
            letter-spacing: -0.03em !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    if 'quiz_manager'not in st.session_state:
        st.session_state.quiz_manager = QuizManager()

    if 'quiz_generated'not in st.session_state:
        st.session_state.quiz_generated = False

    if 'quiz_submitted'not in st.session_state:
        st.session_state.quiz_submitted = False

    if 'rerun_trigger'not in st.session_state:
        st.session_state.rerun_trigger = False
        

    st.title("Study Buddy AI")

    st.sidebar.markdown('<div class="sidebar-label">Quiz Settings</div>', unsafe_allow_html=True)

    question_type = st.sidebar.selectbox(
        "Select Question Type",
        ["Multiple Choice", "Fill in the Blank"],
        index=0,
    )

    topic = st.sidebar.text_input(
        "Enter Topic",
        placeholder="Indian History, geography",
    )

    difficulty = st.sidebar.selectbox(
        "Difficulty Level",
        ["Easy", "Medium", "Hard"],
        index=1,
    )

    num_questions=st.sidebar.number_input(
        "Number of Questions",
        min_value=1,  max_value=10 , value=5
    )

    

    
    if st.sidebar.button("Generate Quiz"):
        st.session_state.quiz_submitted = False

        generator = QuestionGenerator()
        succces = st.session_state.quiz_manager.generate_questions(
            generator,
            topic,question_type,difficulty,num_questions
        )

        st.session_state.quiz_generated= succces
        rerun()

    if st.session_state.quiz_generated and st.session_state.quiz_manager.questions:
        st.header("Quiz")
        st.session_state.quiz_manager.attempt_quiz()

        if st.button("Submit Quiz"):
            st.session_state.quiz_manager.evaluate_quiz()
            st.session_state.quiz_submitted = True
            rerun()

    if st.session_state.quiz_submitted:
        st.header("Quiz Results")
        results_df = st.session_state.quiz_manager.generate_result_dataframe()

        if not results_df.empty:
            correct_count = results_df["is_correct"].sum()
            total_questions = len(results_df)
            score_percentage = (correct_count/total_questions)*100
            st.write(f"Score : {score_percentage}")

            for _, result in results_df.iterrows():
                question_num = result['question_number']
                if result['is_correct']:
                    st.success(f"✅ Question {question_num} : {result['question']}")
                else:
                    st.error(f"❌ Question {question_num} : {result['question']}")
                    st.write(f"Your answer : {result['user_answer']}")
                    st.write(f"Correct answer : {result['correct_answer']}")
                
                st.markdown("-------")

            
            if st.button("Save Results"):
                saved_file = st.session_state.quiz_manager.save_to_csv()
                if saved_file:
                    with open(saved_file,'rb') as f:
                        st.download_button(
                            label="Downlaod Results",
                            data=f.read(),
                            file_name=os.path.basename(saved_file),
                            mime='text/csv'
                        )
                else:
                    st.warning("No results avialble")

if __name__=="__main__":
    main()

        
