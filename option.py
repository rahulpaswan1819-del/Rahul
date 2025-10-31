# app.py
"""
Streamlit app: Non-Liquid Option Algo Simulation (Educational only)

Run:
    streamlit run app.py

Safety:
 - This is a local simulation for research/detection/teaching only.
 - Do NOT adapt this to place real orders or connect to live exchanges.
"""
import streamlit as st
import pandas as pd
import numpy as np

# -------------------------------
# Page config
# -------------------------------
st.set_page_config(page_title="Option Manipulation Simulation", layout="centered")
st.title("📈 Non-Liquid Option Algo Simulation (No Graph)")
st.markdown(
    """
This simulation demonstrates how an *algorithm (acting as both buyer and seller)*  
can manipulate prices in a *non-liquid option* scenario.

**Process Overview**
- Algo starts as Buyer @ ₹20 and Seller @ ₹80  
- Fair Price = ₹40  
- Human places a Buy @ ₹21  
- Algo reacts and moves bid to ₹22  
- Momentum pushes price up above fair value  
- Once 20% above fair (₹48), Algo sells at inflated price to the human  
- Algo then resets back to ₹20/₹80 — leaving the human at a loss.

**Important:** Educational only — intended for analysis/detection/compliance studies.
"""
)

# -------------------------------
# Sidebar Parameters
# -------------------------------
st.sidebar.header("🔧 Simulation Parameters")

fair_price = st.sidebar.number_input("Fair Value of Option (₹)", 1.0, 10000.0, 40.0, step=1.0)
initial_bid = st.sidebar.number_input("Initial Algo Bid (₹)", 1.0, 10000.0, 20.0, step=1.0)
initial_ask = st.sidebar.number_inpu
