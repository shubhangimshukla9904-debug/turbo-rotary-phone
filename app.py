
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Gold Random Correlation Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("gold_with_random_signal.csv")
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")
    return df

df = load_data()

st.title("Gold vs Random Signal Correlation Dashboard")

numeric_cols = df.select_dtypes(include="number").columns
corr_matrix = df[numeric_cols].corr()

st.subheader("Correlation Matrix")
st.dataframe(corr_matrix)

st.subheader("Correlation Heatmap")

fig, ax = plt.subplots(figsize=(6,5))

im = ax.imshow(corr_matrix)

ax.set_xticks(range(len(numeric_cols)))
ax.set_yticks(range(len(numeric_cols)))
ax.set_xticklabels(numeric_cols, rotation=45, ha="right")
ax.set_yticklabels(numeric_cols)

for i in range(len(numeric_cols)):
    for j in range(len(numeric_cols)):
        ax.text(j, i, round(corr_matrix.iloc[i, j], 2),
                ha="center", va="center")

st.pyplot(fig)
