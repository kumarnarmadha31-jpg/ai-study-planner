import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="AI Study Planner with Exam Dates", layout="centered")
st.title("📘 AI-Based Study Planner")
st.write("Generate personalized study plan with each subject's exam date.")

# -------- USER INPUT --------
name = st.text_input("Student Name")

subjects_input = st.text_area(
    "Enter Subjects (comma separated)",
    placeholder="Data Structures, AI, Java"
)

weak_subjects_input = st.text_area(
    "Weak Subjects (comma separated)",
    placeholder="Data Structures"
)

hours_per_day = st.number_input(
    "Study Hours per Day",
    min_value=1,
    max_value=12,
    value=4
)

# -------- SUBJECT WISE EXAM DATES --------
subject_exam_dates = {}
if subjects_input:
    subject_list = [s.strip() for s in subjects_input.split(",")]
    st.subheader("Enter Exam Date for Each Subject")
    for sub in subject_list:
        exam_date = st.date_input(f"{sub} Exam Date", min_value=datetime.today())
        subject_exam_dates[sub] = exam_date

weak_list = [w.strip() for w in weak_subjects_input.split(",") if w.strip() != ""]

# -------- GENERATE STUDY PLAN --------
if st.button("Generate Study Plan"):
    if name == "" or not subjects_input:
        st.error("Please enter Student Name and Subjects")
    else:
        plan = {}
        remaining_hours = hours_per_day

        # Give more time to weak subjects first
        for sub in subject_list:
            if sub in weak_list:
                plan[sub] = 2
                remaining_hours -= 2

        # Distribute remaining hours to other subjects
        other_subjects = [s for s in subject_list if s not in weak_list]
        if other_subjects:
            per_sub = max(1, remaining_hours // len(other_subjects))
            for sub in other_subjects:
                plan[sub] = per_sub

        # -------- OUTPUT --------
        st.success(f"✅ Study Plan for {name}")
        st.subheader("📅 Daily Study Schedule")

        current_date = datetime.today().date()
        for sub, hrs in plan.items():
            exam_date = subject_exam_dates.get(sub)
            day_name = current_date.strftime("%A")
            st.write(f"🔹 {current_date} ({day_name}) : {sub} - {hrs} hour(s) | Exam: {exam_date}")
            current_date += timedelta(days=1)

        st.subheader("🧠 Study Tips")
        st.write("- Study weak subjects first")
        st.write("- Take 5–10 minute breaks every hour")
        st.write("- Revise daily before sleep")

        st.info("All the best for your exams! 🎯")





