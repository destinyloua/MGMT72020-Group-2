import streamlit as st 
import matplotlib.pyplot as plt
from load_data import get_lung_cancer_data
from descriptive_summary import DescriptiveSummary as ds
# How to run (terminal): 
# cd project 
# streamlit run app.py
# ctrl + c to stop running the app

# Page configuration 
st.set_page_config(
    page_title="Lung Cancer Analysis",
    layout="wide"
)

# Data setup 
df = get_lung_cancer_data()
data = ds(df)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "",
    [
        ":material/home: Home",
        ":material/person: Patient Characteristics",
        ":material/smoking_rooms: Lifestyle Factors",
        ":material/park: Environmental Factors"
    ]
)

# Home page 
if page == ":material/home: Home":

    st.title("Lung Cancer Analysis")
    st.header("Group 2: Destiny, Liam, Selena")

    # Description of the project
    st.markdown("""

    This interactive dashboard explores lung cancer data, 
    focusing on three key areas:

    - **Patient Characteristics:** Demographic characteristics of patients.
    - **Lifestyle Factors:** Lifestyle habits and behaviours associated with lung cancer.
    - **Environmental Factors:** Environmental exposures and potential risk factors.

    """)
    
    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

elif page == ":material/person: Patient Characteristics":

    patient_df = df.filter(items=["Gender", "Age", "Age_Group", "Country", "Family_History"])

    st.title("Patient Characteristics")
    st.markdown("""

    This section provides insights into the demographic characteristics of patients. 
    Use the tabs to navigate the type of information you want to display.
    
    """)

    left, middle, right = st.columns(3)

    left.button("Reset", type = "primary", width = "stretch")

    

    if middle.button("Visuals", width = "stretch"):
        st.subheader("Gender Distribution")
        st.image("gender_distribution.png")

        st.subheader("Age Group Distribution")
        st.image("age_group_distribution.png")

    if right.button("Gender Statistics", width = "stretch"):
        st.subheader("Gender Distribution")
        st.write(data.get_category_count("Gender"))

        st.subheader("Age Group Distribution")
        st.write("Mean Age: ", data.calc_mean("Age", patient_df))
        st.write("Median Age: ", data.calc_median("Age", patient_df))
        st.write("Mode Age: ", data.calc_mode("Age", patient_df))
        st.write(data.get_category_count("Age_Group"))

        st.subheader("Country Distribution")
        st.write(data.get_category_count("Country"))

        st.subheader("Family History Distribution")
        st.write(data.get_category_count("Family_History"))



elif page == ":material/smoking_rooms: Lifestyle Factors":

    st.title("Lifestyle Factors")
    st.markdown("""

    This section provides insights into the patient lifestyle factors and behaviours. 
    Use the tabs to navigate the type of information you want to display.
    
    """)

    st.subheader("Smoking Status")
    st.image("smoking_status_distribution.png")

    st.subheader("Alcohol Use")
    st.image("alcohol_use_distribution.png")

    st.subheader("Cigarettes Per Day")
    st.image("cigarettes_per_day_distribution.png")

    st.subheader("Exercise Frequency")
    st.image("exercise_frequency_distribution.png")


elif page == ":material/park: Environmental Factors":

    st.title("Environmental Factors")
    st.markdown("""

    This section provides insights into the environmental factors and exposures. 
    Use the tabs to navigate the type of information you want to display.
    
    """)

    st.subheader("Air Pollution Exposure")
    st.image("air_pollution_heatmap.png")
