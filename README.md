# 📱 Google Play Store Analytics – Data Analysis Internship Project

An interactive data analytics project focused on exploring Google Play Store applications, understanding app performance, identifying market trends, and generating meaningful business insights through Python, Pandas, Plotly, and Streamlit.

🔗 **Live Dashboard:** [View Interactive Streamlit Dashboard](https://app-play-store-analysis-fxuqch5ugrfxwhraskfcwk.streamlit.app/)

📂 **GitHub Repository:** [Google Play Store Analysis](https://github.com/suarj-thange/Google-Play-Store-Analysis)

---

## 📌 Project Overview

This project was developed as part of my Data Analytics Internship. The objective was to analyze Google Play Store application data and transform raw datasets into meaningful insights that can support business decisions.

The project covers data cleaning, preprocessing, exploratory analysis, statistical calculations, interactive visualizations, and dashboard development.

A Streamlit web application was developed to bring all six analytical tasks together in one interactive dashboard.

## 🎯 Project Objectives

- Analyze application performance across different categories.
- Understand app ratings, installs, reviews, pricing, and user engagement.
- Identify high-performing application categories.
- Explore relationships between different app performance metrics.
- Develop interactive visualizations to communicate analytical findings.
- Generate data-driven insights to support business decision-making.

## 🛠️ Technologies & Tools Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and programming |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical calculations |
| SciPy | Statistical analysis and hierarchical clustering |
| Plotly | Interactive data visualizations |
| Streamlit | Interactive dashboard development |
| HTML | Saved interactive chart integration |
| Git & GitHub | Version control and project hosting |
| VS Code | Development environment |

## 📊 Dataset Description

The project uses Google Play Store application data and user review data.

**Main datasets:**

- `Play Store Data.csv` – Application information, including app name, category, rating, reviews, size, installs, price, content rating, and last updated date.
- `User Reviews.csv` – User review information and sentiment-related data.

**Key analytical attributes:**

- App Name
- Category
- Rating
- Reviews
- Installs
- Size
- Type (Free/Paid)
- Price
- Content Rating
- Last Updated
- Android Version
- Sentiment

## ⚙️ Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Data Transformation
4. Exploratory Data Analysis
5. Statistical Analysis and KPI Calculation
6. Interactive Visualization Development
7. Streamlit Dashboard Integration
8. Cloud Deployment
9. Business Insights and Recommendations

**Overall workflow:**

`Raw Datasets` → `Data Cleaning` → `Data Analysis` → `Visualization` → `Streamlit Dashboard` → `Business Insights`

---

## 📈 Six Analytical Tasks

### Task 1: Category Performance Analysis – Heatmap & Hierarchical Clustering

**Objective:** Identify high-performing application categories using multiple performance indicators.

**Key activities:**
- Cleaned and filtered application data based on predefined conditions.
- Calculated category-level performance metrics.
- Analyzed weighted ratings, total reviews, installs, average app size, and engagement rate.
- Used adjustable metric weights to calculate composite performance scores.
- Applied Z-score normalization and raw-value analysis.
- Identified the top-performing categories.
- Used Ward's hierarchical clustering to explore similarities between categories.

**Visualization:** Interactive heatmap and hierarchical clustering analysis.

**Business Value:** Helps identify strong application categories and understand the factors contributing to their performance.

### Task 2: Interactive Sunburst Visualization

**Objective:** Explore the hierarchical distribution of applications across categories and related dimensions.

**Key activities:**
- Prepared the filtered dataset for hierarchical visualization.
- Created an interactive Sunburst chart using Plotly.
- Represented category-level and application-level information through hierarchical segments.
- Enabled users to explore different levels through interactive drill-down.

**Visualization:** Interactive Sunburst chart.

**Business Value:** Helps understand the distribution of applications across categories and subcategories.

### Task 3: Category Performance Ranking – Radar Chart

**Objective:** Compare application categories using multiple performance metrics.

**Key activities:**
- Cleaned and transformed installs, reviews, ratings, prices, Android versions, and app sizes.
- Calculated estimated revenue for paid applications.
- Applied predefined filtering conditions.
- Identified the top five categories based on installs.
- Calculated average installs, weighted ratings, total reviews, average size, revenue, and engagement.
- Used percentile-based normalization to compare different metrics.
- Calculated composite performance scores.

**Visualization:** Interactive Radar Chart.

**Business Value:** Helps compare category performance and identify areas with growth opportunities.

### Task 4: Calendar Heatmap Analysis

**Objective:** Explore application update patterns using the Last Updated date.

**Key activities:**
- Converted application update dates into a suitable date format.
- Prepared calendar-based data for visualization.
- Analyzed the distribution of app updates across available dates.
- Used color intensity to represent update activity.

**Visualization:** Interactive Calendar Heatmap.

**Business Value:** Helps understand application update patterns and identify periods of higher update activity.

**Data Limitation:** The available dataset provides the last updated date rather than complete historical monthly activity records.

### Task 5: Hexbin Density Analysis

**Objective:** Identify the concentration and distribution of observations through a hexagonal density visualization.

**Key activities:**
- Prepared the required data for density analysis.
- Grouped nearby observations into hexagonal bins.
- Used color intensity to represent observation concentration.
- Developed an interactive Plotly visualization.
- Integrated the saved HTML chart into the Streamlit dashboard.

**Visualization:** Interactive Hexbin Density Chart.

**Business Value:** Helps identify dense regions, patterns, and relationships within the analyzed data.

### Task 6: Interactive Streamgraph Analysis

**Objective:** Understand how different categories or groups contribute and change across an ordered dimension.

**Key activities:**
- Prepared data for streamgraph visualization.
- Organized the required values across the selected dimension.
- Used stacked flowing areas to represent changes in contribution.
- Designed an interactive HTML-based visualization.
- Integrated the visualization into the Streamlit dashboard.

**Visualization:** Interactive Streamgraph.

**Business Value:** Helps understand changes in the relative contribution of different groups over the selected dimension.

---

## 📊 Dashboard Features

The Streamlit dashboard brings the analytical tasks together in one application.

- Six dedicated analytical task sections.
- Interactive Plotly visualizations.
- Dynamic filtering and metric selection where supported.
- KPI and category-level performance analysis.
- Interactive HTML chart integration.
- User-friendly dashboard navigation.
- Cloud deployment for browser-based access.

## 🚀 Run the Project Locally

Follow these steps to run the project on your computer.

### 1. Clone the Repository

```bash
git clone https://github.com/suarj-thange/Google-Play-Store-Analysis.git
```

### 2. Navigate to the Project Folder

```bash
cd Google-Play-Store-Analysis
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run Dashboard/app.py
```

The application will open in your default browser.

## ☁️ Deployment

The interactive dashboard is deployed using **Streamlit Community Cloud**.

🔗 [Open Live Google Play Store Analytics Dashboard](https://app-play-store-analysis-fxuqch5ugrfxwhraskfcwk.streamlit.app/)

The deployed application allows users to explore the project through a web browser without setting up the development environment locally.

## 📑 Project Report

The detailed internship report documents the project objectives, dataset preparation, six analytical tasks, visualizations, technical challenges, solutions, and learning outcomes.


## 🎓 Skills Gained

Through this project, I gained practical experience in:

- Python programming and data manipulation.
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Statistical analysis and data normalization.
- Interactive data visualization using Plotly.
- Dashboard development using Streamlit.
- Data-driven business insights.
- Git, GitHub, and cloud deployment.
- Debugging and resolving deployment issues.

## 🔮 Future Enhancements

- Add more advanced analytical visualizations.
- Integrate predictive analytics and machine learning models.
- Improve dashboard filtering and user interaction.
- Include additional app performance indicators.
- Expand the analysis with more recent application datasets.

## 👨‍💻 Author

**Suraj Anil Thange**

Data Analytics | Python | SQL | Power BI | Excel | Streamlit

- GitHub: [suarj-thange](https://github.com/suarj-thange)

---

⭐ If you find this project useful, feel free to explore the repository and the live dashboard.

**Thank you for visiting!**
