# 🍽️ Local Food Wastage Management System

Welcome to the **Local Food Wastage Management System** project! This platform bridges the gap between surplus food providers (restaurants, grocery stores, individuals) and receivers in need (NGOs, shelters, individuals) to reduce food waste and fight food insecurity in local communities.

---

## 🚀 Project Overview

Food wastage is a global issue where a huge quantity of surplus food is discarded while many people face hunger. This project tackles this problem by developing an end-to-end system that:

- Allows food providers to list their surplus food.
- Enables NGOs and individuals to discover and claim available food.
- Manages food listings, claims, and user information using an SQL database.
- Provides an interactive and user-friendly frontend built with **Streamlit** for real-time interaction, filtering, and visualization.

---

## 🛠️ Key Features

- **Database Setup:** Uses SQLite to store providers, receivers, food listings, and claims data.
- **Data Loading & Management:** Loads CSV datasets and supports CRUD operations (Add, Remove, Claim food).
- **Data Visualization:** Interactive charts for exploring food types, claim status, locations, and time trends with Matplotlib & Seaborn.
- **User Interaction:** Streamlit interface allows smooth filtering, listing, and claiming of surplus food.
- **Real-Time Updates:** Reflects changes dynamically with database transactions.
- **Full-Stack Solution:** Combines backend, frontend, and data science for practical community impact.

---

## 📊 Machine Learning Pipeline

The project explores predictive modeling to understand factors influencing the success of food claims using these ML models:

- **Logistic Regression**
- **Random Forest Classifier**
- **XGBoost**

---

## 🧰 Technologies Used

- Python 3
- Streamlit (Web App Framework)
- SQLite (Database)
- Pandas & NumPy (Data Handling)
- Matplotlib & Seaborn (Data Visualization)
- Scikit-learn & XGBoost (Machine Learning)

---

## 🔥 How to Use the App

1. Run the Streamlit app using the `food.py` script.
2. Explore the data overview and summary stats.
3. Filter available food listings by type and location.
4. Add new surplus food listings or remove outdated ones.
5. Claim food items through the interactive UI.
6. View detailed charts and insights about food waste and claim status.

---
## Read the requirements.txt file and use this below command in command prompt
pip install -r requirements.txt

## 📁 File Structure

- **LocalFoodWasteManagement1-1.ipynb**: Complete data analysis, preprocessing, EDA, and ML modeling.
- **food.py**: Streamlit app source code integrating database, filters, CRUD actions, and visualizations.
- **providers_data.csv**: Dataset of food providers.
- **receivers_data.csv**: Dataset of food receivers.
- **food_listings_data.csv**: Dataset of surplus food listings.
- **claims_data.csv**: Dataset of food claim transactions.

---

## 🙌 Acknowledgments

Developed by **Dhruv Tamirisa** as an individual capstone project focused on reducing food waste through technology.

---

## 📬 Contact

For questions or feedback, please reach out to the developer or check the GitHub repository linked in the project files.

---

Thank you for being part of the mission to reduce food wastage and support food redistribution! 🌍🍲💚
