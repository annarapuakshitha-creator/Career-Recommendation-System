import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Career Recommendation System",
    page_icon="🎯"
)

# Title
st.title("🎯 Career Recommendation System")
st.write("Select your interests and discover suitable career paths.")

# Career Database
careers = {
    "Software Developer": ["Coding", "Technology", "Problem Solving"],
    "Data Scientist": ["Coding", "Mathematics", "AI"],
    "AI Engineer": ["Coding", "AI", "Technology"],
    "UI/UX Designer": ["Design", "Creativity"],
    "Graphic Designer": ["Design", "Creativity", "Technology"],
    "Digital Marketer": ["Communication", "Creativity"],
    "Content Writer": ["Communication", "Creativity"],
    "Business Analyst": ["Communication", "Problem Solving"],
    "Data Analyst": ["Mathematics", "Technology", "Problem Solving"],
    "Cyber Security Analyst": ["Technology", "Problem Solving"],
}

# Extract all unique interests
all_interests = sorted(
    list(set(
        interest
        for values in careers.values()
        for interest in values
    ))
)

# User Input
selected_interests = st.multiselect(
    "Select Your Interests:",
    all_interests
)

# Recommendation Button
if st.button("Get Career Recommendations"):

    if not selected_interests:
        st.warning("Please select at least one interest.")
    else:

        recommendations = []

        for career, interests in careers.items():

            matched = len(
                set(selected_interests).intersection(interests)
            )

            score = (matched / len(selected_interests)) * 100

            if score > 0:
                recommendations.append((career, score))

        recommendations.sort(
            key=lambda x: x[1],
            reverse=True
        )

        st.subheader("Recommended Careers")

        for career, score in recommendations:
            st.write(
                f"✅ {career} — Match Score: {score:.0f}%"
            )

        st.success("Recommendations generated successfully!")