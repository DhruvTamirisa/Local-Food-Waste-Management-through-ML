import streamlit as st
import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# ---------- CONFIG ----------
st.set_page_config(page_title="Local Food Wastage Management System", layout="wide")

# ---------- DATABASE SETUP ----------
@st.cache_resource
def init_db():
    # Add check_same_thread=False for thread safety!
    conn = sqlite3.connect('food_waste.db', check_same_thread=False)
    cursor = conn.cursor()
    # Providers table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS providers (
        Provider_ID INTEGER PRIMARY KEY,
        Name TEXT,
        Type TEXT,
        Address TEXT,
        City TEXT,
        Contact TEXT
    )
    ''')
    # Receivers table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS receivers (
        Receiver_ID INTEGER PRIMARY KEY,
        Name TEXT,
        Type TEXT,
        City TEXT,
        Contact TEXT
    )
    ''')
    # Food Listings table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS food_listings (
        Food_ID INTEGER PRIMARY KEY,
        Food_Name TEXT,
        Quantity INTEGER,
        Expiry_Date TEXT,
        Provider_ID INTEGER,
        Provider_Type TEXT,
        Location TEXT,
        Food_Type TEXT,
        Meal_Type TEXT
    )
    ''')
    # Claims table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS claims (
        Claim_ID INTEGER PRIMARY KEY,
        Food_ID INTEGER,
        Receiver_ID INTEGER,
        Status TEXT,
        Timestamp TEXT
    )
    ''')
    conn.commit()
    return conn

conn = init_db()

# ---------- DATA LOADING ----------
@st.cache_data
def load_data():
    providers = pd.read_csv('providers_data.csv')
    receivers = pd.read_csv('receivers_data.csv')
    food_listings = pd.read_csv('food_listings_data.csv')
    claims = pd.read_csv('claims_data.csv')
    return providers, receivers, food_listings, claims

providers_df, receivers_df, food_listings_df, claims_df = load_data()

st.title("Local Food Wastage Management System")
st.markdown("""
This platform connects **restaurants/individuals** with surplus food to **NGOs/Individuals/Shelters** in need, aiming to reduce food waste and food insecurity.
""")
st.sidebar.header("Actions & Filters")

# ---------- DATA OVERVIEW ----------
st.header("Overview & Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Number of Providers", providers_df.shape[0])
col2.metric("Number of Receivers", receivers_df.shape[0])
col3.metric("Food Listings", food_listings_df.shape[0])
col4.metric("Claims Made", claims_df.shape[0])

with st.expander("Show Sample Dataframes"):
    st.subheader("Providers")
    st.dataframe(providers_df.head(10))
    st.subheader("Receivers")
    st.dataframe(receivers_df.head(10))
    st.subheader("Food Listings")
    st.dataframe(food_listings_df.head(10))
    st.subheader("Claims")
    st.dataframe(claims_df.head(10))

# ---------- FILTER FOOD LISTINGS ----------
st.header("Available Food Listings")
food_type_options = ['All'] + sorted(food_listings_df['Food_Type'].unique())
filter_food_type = st.sidebar.selectbox('Filter by Food Type', food_type_options)
location_options = ['All'] + sorted(food_listings_df['Location'].unique())
filter_location = st.sidebar.selectbox('Filter by Location', location_options)
filtered_food = food_listings_df.copy()
if filter_food_type != 'All':
    filtered_food = filtered_food[filtered_food['Food_Type'] == filter_food_type]
if filter_location != 'All':
    filtered_food = filtered_food[filtered_food['Location'] == filter_location]
st.dataframe(filtered_food.sort_values('Expiry_Date'), use_container_width=True)

# ---------- CHARTS & ANALYSIS ----------
st.header("Exploratory Data & Charts")
with st.expander("Top Food Types (Count Plot)", expanded=True):
    food_types = food_listings_df['Food_Type'].value_counts().reset_index()
    plt.figure(figsize=(7, 4))
    sns.barplot(x='Food_Type', y='Food_Type', data=food_types)
    plt.xlabel("Food Type")
    plt.ylabel("Count")
    plt.title("Distribution of Food Types")
    st.pyplot(plt)

with st.expander("Claim Status Distribution", expanded=False):
    status_counts = claims_df['Status'].value_counts()
    plt.figure(figsize=(6, 4))
    sns.barplot(x=status_counts.index, y=status_counts.values)
    plt.title("Claim Status Distribution")
    plt.xlabel("Status")
    plt.ylabel("Count")
    st.pyplot(plt)

with st.expander("Claims over Time (Line Chart)", expanded=False):
    claims_df['Date'] = pd.to_datetime(claims_df['Timestamp'], errors='coerce').dt.date
    claims_time = claims_df.groupby('Date')['Claim_ID'].count().reset_index()
    plt.figure(figsize=(10, 4))
    sns.lineplot(x='Date', y='Claim_ID', data=claims_time)
    plt.title("Claims Made Over Time")
    st.pyplot(plt)

with st.expander("Top Claim Locations", expanded=False):
    merged_claims = pd.merge(claims_df, food_listings_df, on='Food_ID')
    loc_counts = merged_claims['Location'].value_counts().nlargest(10)
    plt.figure(figsize=(7, 4))
    sns.barplot(y=loc_counts.index, x=loc_counts.values, orient='h')
    plt.xlabel("Number of Claims")
    plt.ylabel("Location")
    plt.title("Top 10 Claim Locations")
    st.pyplot(plt)

# ---------- CRUD FUNCTIONALITY ----------
st.header("Food Listing Actions")
action = st.sidebar.radio("What do you want to do?", ["Add Listing", "Remove Listing", "Claim Food"])

if action == "Add Listing":
    st.subheader("Add a Surplus Food Listing")
    with st.form("add_food_form"):
        fname = st.text_input("Food Name")
        quantity = st.number_input("Quantity", min_value=1, step=1)
        expiry_date = st.date_input("Expiry Date")
        provider_id = st.selectbox("Provider", providers_df["Provider_ID"])
        provider_type = providers_df.loc[providers_df["Provider_ID"] == provider_id, "Type"].iloc[0]
        location = st.text_input("Location")
        food_type = st.selectbox("Food Type", food_type_options[1:])
        meal_type = st.selectbox("Meal Type", sorted(food_listings_df["Meal_Type"].unique()))
        submitted = st.form_submit_button("Add Listing")
        if submitted:
            new_row = {
                "Food_Name": fname,
                "Quantity": int(quantity),
                "Expiry_Date": expiry_date.strftime("%Y-%m-%d"),
                "Provider_ID": provider_id,
                "Provider_Type": provider_type,
                "Location": location,
                "Food_Type": food_type,
                "Meal_Type": meal_type
            }
            pd.DataFrame([new_row]).to_sql('food_listings', conn, if_exists='append', index=False)
            st.success("Food listing added successfully.")

elif action == "Remove Listing":
    st.subheader("Remove a Food Listing")
    food_id = st.number_input("Food ID to Remove", min_value=1, step=1)
    if st.button("Remove"):
        cur = conn.cursor()
        cur.execute('DELETE FROM food_listings WHERE Food_ID=?', (food_id,))
        conn.commit()
        st.success(f"Removed food listing with ID {food_id}")

elif action == "Claim Food":
    st.subheader("Claim Surplus Food")
    claim_food_id = st.number_input("Food ID to Claim", min_value=1, step=1)
    receiver_id = st.selectbox("Receiver", receivers_df["Receiver_ID"])
    if st.button("Claim"):
        cur = conn.cursor()
        # Always create a fresh DataFrame connection for thread-safety
        existing_claim = pd.read_sql(f"SELECT * FROM claims WHERE Food_ID={claim_food_id}", conn)
        if not existing_claim.empty and (
            existing_claim["Status"].iloc[0] in ["Pending", "Completed"]
        ):
            st.error("Food already claimed or pending/completed.")
        else:
            cur.execute(
                "INSERT INTO claims (Food_ID, Receiver_ID, Status, Timestamp) VALUES (?, ?, 'Pending', ?)",
                (claim_food_id, receiver_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )
            conn.commit()
            st.success(f"Claim request recorded for Food ID {claim_food_id}.")

st.info("This app demonstrates a full-stack solution for community-driven food waste reduction using SQL + Streamlit + Data Science.")
st.write("**Developer:** Dhruv Tamirisa | **Contact:** [Add your contact info or GitHub link here]")
