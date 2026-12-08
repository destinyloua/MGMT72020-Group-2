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
    st.subheader("Group 2: Destiny, Liam, Selena")

    # Description of the project
    st.markdown("""

    This interactive web app explores lung cancer data, 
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
        st.write(
            "This bar chart shows the distribution of gender among patients. " \
            "Most patients in the dataset are male at about 62.4% and the remaining 37.6% are female."
        )

        st.subheader("Age Group Distribution")
        st.image("age_group_distribution.png")
        st.write(
            "This bar chart shows the distribution of age groups among patients. " \
            "Most patients fall into the 50-59 and 60-69 age groups."
        )
        
    if right.button("Statistics", width = "stretch"):
        st.subheader("Gender Distribution")
        st.write(data.get_category_count("Gender"))

        st.subheader("Age Group Distribution")
        st.write("Mean Age: ", f"{data.calc_mean('Age', patient_df):.2f}")
        st.write("Median Age: ", f"{data.calc_median('Age', patient_df):.2f}")
        st.write("Mode Age: ", f"{data.calc_mode('Age', patient_df):.2f}")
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

    left, middle, right = st.columns(3)

    left.button("Reset", type = "primary", width = "stretch")

    if middle.button("Visuals", width = "stretch"):
        st.subheader("Smoking Status")
        st.image("smoking_status_distribution.png")
        st.write(
            "This bar chart shows the distribution of smoking status among patients. " \
            "It is interesting to note that the majority of patients have never smoked."
        )

        st.subheader("Alcohol Use")
        st.image("alcohol_use_distribution.png")
        st.write(
            "This bar chart shows the distribution of alcohol use among patients. " \
            "Most patients reported moderate or no alcohol use, but it is unclear how alcohol use was measured."
        )

        st.subheader("Cigarettes Per Day")
        st.image("cigarettes_per_day_distribution.png")
        st.write(
            "This bar chart shows the distribution of cigarettes smoked per day among patients. " \
            "The majority of patients reported smoking less than 10 cigarettes per day."
        )

        st.subheader("Exercise Frequency")
        st.image("exercise_frequency_distribution.png")
        st.write(
            "This bar chart shows the distribution of exercise frequency among patients. " \
            "Most patients reported low to moderate exercise frequency, but the exact type of exercise is unknown."
        )

    if right.button("Statistics", width = "stretch"):
        lifestyle_df = df.filter(items=["Smoking_Status", "Cigarettes_Per_Day", "Alcohol_Use", "Exercise_Frequency"])
        smoker_count = lifestyle_df["Smoking_Status"].value_counts(dropna=True)
        current_smokers = lifestyle_df["Smoking_Status"] == "Current Smoker"

        st.subheader("Smoking Status Distribution")
        st.write("Mean Cigarettes per day: " f"{data.calc_mean('Cigarettes_Per_Day', lifestyle_df[current_smokers]):.2f}")
        st.write("Median Cigarettes per day: " f"{data.calc_median('Cigarettes_Per_Day', lifestyle_df[current_smokers]):.2f}")
        st.write("Mode Cigarettes per day: " f"{data.calc_mode('Cigarettes_Per_Day', lifestyle_df[current_smokers]):.2f}")
        st.write(smoker_count)

        st.subheader("Alcohol Use Distribution")
        st.write(data.get_category_count("Alcohol_Use"))

        st.subheader("Cigarettes Per Day Distribution")
        st.write(data.get_category_count("Cigarettes_Per_Day"))

        st.subheader("Exercise Frequency Distribution")
        st.write(data.get_category_count("Exercise_Frequency"))

elif page == ":material/park: Environmental Factors":

    st.title("Environmental Factors")
    st.markdown("""

    This section provides insights into the environmental factors and exposures. 
    Use the tabs to navigate the type of information you want to display.
    
    """)
    
    left, middle, right = st.columns(3)

    left.button("Reset", type = "primary", width = "stretch")

    if middle.button("Visuals", width = "stretch"):
        st.subheader("Air Pollution Exposure by WHO Region")
        st.image("air_pollution_heatmap.png")
        st.write(
            "This heatmap shows the distribution of air pollution levels across different regions. " \
            "The Western Pacific region has the highest number of patients who were exposed to high levels " \
            "of air pollution."
        )

    if right.button("Statistics", width = "stretch"):
        st.subheader("West pacific Countries with High Air Pollution Exposure")
        st.write("The following countries in the Western Pacific region have patients who were exposed to high levels of air pollution:")
        west_pac = df[df["WHO_Region"] == "Western Pacific"]
        high_west_pac = west_pac[west_pac["Air_Pollution_Exposure"] == "High"]
        high_west_filtered = high_west_pac.filter(items=["WHO_Region", "Country", "Air_Pollution_Exposure"])
        high_countries = high_west_filtered["Country"].unique()

        st.write(high_countries)
        
