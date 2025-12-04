# app.py
import streamlit as st
import pandas as pd
from faker import Faker
import random

# --- CONFIGURATION ---
# This is the password you will sell to your clients
SECRET_PASSWORD = "buy_at_my_shop" 

fake = Faker()

def generate_data(rows):
    data = []
    # To ensure uniqueness in this batch, we use a set
    seen_emails = set()
    
    while len(data) < rows:
        first = fake.first_name()
        last = fake.last_name()
        domain = random.choice(["gmail.com", "yahoo.com", "outlook.com", "consulting.net"])
        email = f"{first.lower()}.{last.lower()}@{domain}"
        
        if email in seen_emails:
            continue
            
        seen_emails.add(email)
        
        row = {
            "Full Name": f"{first} {last}",
            "Email": email,
            "Phone": f"{random.randint(200,999)}-{random.randint(200,999)}-{random.randint(1000,9999)}",
            "Address": fake.street_address(),
            "City": fake.city(),
            "State": fake.state(),
            "Zip": fake.zipcode(),
            "Country": "United States"
        }
        data.append(row)
    return pd.DataFrame(data)

# --- WEBSITE LAYOUT ---
st.set_page_config(page_title="VIP Data Generator", page_icon="💎")

st.title("💎 Premium Lead Generator")
st.write("Generate exclusive, synthetic US contact data for testing.")

# --- PAYWALL LOCK ---
password = st.sidebar.text_input("Enter Client Password", type="password")

if password == SECRET_PASSWORD:
    st.sidebar.success("Access Granted")
    
    # The Main Tool
    rows_wanted = st.slider("Rows to generate", 10, 1000, 100)
    
    if st.button("Generate New Data"):
        with st.spinner("Creating unique records..."):
            df = generate_data(rows_wanted)
            st.dataframe(df)
            
            # Download Button
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "⬇️ Download CSV",
                csv,
                "leads_data.csv",
                "text/csv"
            )
else:
    st.info("🔒 This tool is locked. Please purchase an access key to generate data.")
    st.stop()