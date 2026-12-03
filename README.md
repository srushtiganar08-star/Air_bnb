# 🏡 Airbnb Data Analytics Dashboard

An interactive web-based dashboard built using Python, Streamlit, Pandas, NumPy, and Plotly to analyse Airbnb listing data.

This project helps users explore Airbnb listings, pricing patterns, availability trends, host performance, customer preferences, reviews, and potential price outliers through interactive visualisations.

The application allows users to upload their own CSV dataset directly through the Streamlit interface. The 35 MB dataset does not need to be uploaded to GitHub.

---

## 📌 Project Overview

The Airbnb Data Analytics project focuses on understanding listing distribution, pricing behaviour, availability, host performance, and customer reviews.

The dashboard provides interactive charts, KPI cards, filters, and data exploration features to make the analysis easy to understand.

### Main Objectives

- Analyse Airbnb listings across different locations.
- Identify areas with the highest and lowest average prices.
- Understand room-type distribution.
- Analyse availability trends.
- Identify top-performing hosts.
- Explore customer preferences.
- Analyse reviews and ratings.
- Detect unusual pricing patterns and outliers.

---

## ✨ Dashboard Features

### 1. Overview Dashboard
- Total Airbnb Listings
- Average Price
- Total Hosts
- Total Reviews
- Average Availability

### 2. Location & Listings Analysis
- Listings across different neighbourhoods.
- Top neighbourhoods by listing count.
- Room-type distribution across locations.
- Average price by neighbourhood.

### 3. Pricing Analysis
- Average price by room type.
- Price distribution.
- Highest-priced neighbourhoods.
- Lowest-priced neighbourhoods.
- Average service fee.

### 4. Availability Trends
- Availability distribution.
- Average availability by review month.
- Listings by review year.

### 5. Host Analysis
- Top 10 hosts by listings.
- Top hosts by total reviews.
- Host verification analysis.
- Average ratings by host verification.

### 6. Customer Preferences
- Room-type distribution.
- Average reviews by room type.
- Popular neighbourhoods based on reviews.

### 7. Anomaly Detection & Outliers
- Price distribution using box plots.
- IQR-based outlier detection.
- Identification of unusually high or low prices.

### 8. Reviews & Ratings Analysis
- Average ratings by neighbourhood.
- Top hosts by ratings.
- Price vs. review rating analysis.

### 9. Dataset Explorer
- Interactive dataset table.
- Search functionality.
- Filtered dataset view.
- Download cleaned CSV data.

---

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application development |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical calculations |
| Plotly | Interactive data visualisation |
| Plotly Express | Charts and graphs |
| Git | Version control |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

---

## 📁 Project Structure

```text
Airbnb-Data-Analytics/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

### File Description

- `app.py` – Main Streamlit application.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.
- `.gitignore` – Excludes unnecessary and large files from GitHub.
- `.streamlit/config.toml` – Streamlit application configuration.

---

## 📊 Dataset Information

The application uses an Airbnb CSV dataset containing listing-related information.

Some expected dataset columns include:

- Name
- Host ID
- Host Name
- Neighbourhood Group
- Neighbourhood
- Room Type
- Price
- Service Fee
- Minimum Nights
- Number of Reviews
- Last Review
- Reviews Per Month
- Review Rate Number
- Availability 365
- Construction Year

The application supports common variations in column names. Some visualisations require specific columns to be available.

---

## 📤 Dataset Upload Instructions

**Important:** The Airbnb dataset is approximately 35 MB. Therefore, it is not included in the GitHub repository.

Users can upload the dataset directly through the Streamlit application.

Steps:

1. Open the deployed Streamlit web application.
2. Navigate to the left sidebar.
3. Click on the CSV upload button.
4. Select the Airbnb dataset from your computer.
5. Wait for the dataset to load.
6. Explore the interactive dashboard.

The application processes the uploaded dataset and displays the analysis automatically.

### Dataset Upload Configuration

The project uses the following Streamlit configuration:

```toml
[server]
maxUploadSize = 100

[browser]
gatherUsageStats = false
```

This configures the application to accept CSV files up to 100 MB, subject to hosting platform restrictions.

---

## ⚙️ Installation & Setup Guide

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Folder

```bash
cd Airbnb-Data-Analytics
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

For Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Streamlit Application

```bash
streamlit run app.py
```

### Step 6: Open the Dashboard

The application will open automatically in your browser.

If it does not open, visit:

```text
http://localhost:8501
```

Upload your Airbnb CSV file using the sidebar.

---

## 📦 Requirements

The project requires the following Python libraries:

```text
streamlit
pandas
numpy
plotly
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## ☁️ GitHub & Streamlit Deployment

The project can be deployed using Streamlit Community Cloud.

### Deployment Steps

1. Upload the project source files to GitHub.
2. Do not upload the 35 MB CSV dataset.
3. Visit Streamlit Community Cloud.
4. Connect your GitHub account.
5. Select your Airbnb repository.
6. Select `app.py` as the main application file.
7. Click Deploy.
8. Open the deployed application.
9. Upload the Airbnb CSV using the upload button.

**Deployment:** https://share.streamlit.io/

Note: Streamlit Community Cloud has its own resource and upload restrictions. A 35 MB dataset may require sufficient application memory to load and process.

---

## 🔍 Data Analysis Methodology

### Data Cleaning
- Standardising column names.
- Handling missing values.
- Converting price and service fee into numeric formats.
- Converting date columns.
- Preparing data for analysis.

### Exploratory Data Analysis (EDA)
- Statistical summaries.
- Group-wise comparisons.
- Distribution analysis.
- Trend analysis.

### Data Visualisation
- Bar Charts
- Pie Charts
- Histograms
- Box Plots
- Line Charts
- Scatter Plots

### Outlier Detection

The project uses the Interquartile Range (IQR) method.

IQR = Q3 - Q1

Lower Boundary = Q1 - 1.5 × IQR

Upper Boundary = Q3 + 1.5 × IQR

Values outside these boundaries are identified as potential outliers.

---

## 🎯 Project Outcome

The Airbnb Data Analytics Dashboard provides an interactive platform to understand Airbnb listing data.

It helps users:

- Understand location-wise listing distribution.
- Compare prices across different room types.
- Explore availability patterns.
- Identify popular hosts and neighbourhoods.
- Analyse customer reviews and ratings.
- Identify potential pricing anomalies.

The project demonstrates practical applications of Python, Exploratory Data Analysis, Data Visualisation, and Streamlit Web Application Development.

---

## 👩‍💻 Author

**Srushti Ganar**

Project: Airbnb Data Analytics Dashboard

Technologies: Python | Streamlit | Pandas | NumPy | Plotly

---

⭐ If you find this project useful, consider giving the repository a star!

