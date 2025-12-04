import streamlit as st
import pandas as pd
from faker import Faker
import random

# --- CONFIGURATION ---
SECRET_PASSWORD = "vip_client_202356" 

fake = Faker()

def generate_data(rows):
    data = []
    seen_emails = set()
    
    while len(data) < rows:
        # 1. Generate Basic Info
        first = fake.first_name()
        last = fake.last_name()
        
        # 2. Create Email
        domain = random.choice(["gmail.com", "yahoo.com", "outlook.com", "hotmail.com"])
        email = f"{first.lower()}.{last.lower()}@{domain}"
        
        # 3. Check Uniqueness
        if email in seen_emails:
            continue
        seen_emails.add(email)
        
        # 4. Generate Location Details
        street = fake.street_address().lower()
        city = fake.city().lower()
        state = fake.state().lower() # Using full state name like "montana"
        zip_code = fake.zipcode()
        
        # Match the "Location" format from your image: "city, state, united states"
        full_location = f"{city}, {state}, united states"
        
        # 5. Build the Row (Exact headers from your image)
        row = {
            "Full name": f"{first.lower()} {last.lower()}",
            "Emails": email,
            "Phone Number": f"{random.randint(200,999)}{random.randint(200,999)}{random.randint(1000,9999)}",
            "Street Address": street,
            "Postal Code": zip_code,
            "Locality": city,
            "Location": full_location
        }
        data.append(row)
        
    return pd.DataFrame(data)

# --- WEBSITE LAYOUT ---
st.set_page_config(page_title="Data Generator", page_icon="📂")

st.title("📂 Synthetic Data Generator")

# Paywall
password = st.sidebar.text_input("Enter Password", type="password")

if password == SECRET_PASSWORD:
    st.sidebar.success("Unlocked")
    
    rows_wanted = st.slider("Rows to generate", 10, 1000, 100)
    
    if st.button("Generate Data"):
        df = generate_data(rows_wanted)
        st.dataframe(df) # Show preview
        
        # CSV Download
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "Download CSV",
            csv,
            "synthetic_data.csv",
            "text/csv"
        )
else:
    st.warning("Please enter the password to access the tool.")