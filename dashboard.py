import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Title
st.title("Fast Food A/B Testing Dashboard")

# Load data
df = pd.read_csv("datasets/WA_Marketing-Campaign.csv")

# Weekly Sales Trend
st.subheader("Weekly Sales Trend by Promotion")

weekly_avg = df.groupby(["week", "Promotion"])["SalesInThousands"].mean().reset_index()

fig1, ax1 = plt.subplots()
sns.lineplot(data=weekly_avg, x="week", y="SalesInThousands", hue="Promotion", marker="o", ax=ax1)
ax1.set_title("Average Weekly Sales")
ax1.set_ylabel("Sales in Thousands")
ax1.grid(True, linestyle="--", alpha=0.5)
st.pyplot(fig1)