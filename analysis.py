import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load
df = pd.read_csv("data/metadata.csv")
print(df.shape)
print(df.info())

# Check missing values
print(df.isnull().sum().sort_values(ascending=False).head(10))

# Convert date column
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Example derived column
df['abstract_word_count'] = df['abstract'].astype(str).str.split().apply(len)

# Basic stats
print(df['year'].value_counts().sort_index())

# Publications over time
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(8,4))
sns.barplot(x=year_counts.index, y=year_counts.values, color="skyblue")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# Top journals
top_journals = df['journal'].value_counts().head(10)
print(top_journals)


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

@st.cache_data
def load_data():
    df = pd.read_csv("data/metadata.csv")
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research metadata.")

# Filter by year
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select Year Range",
                       min_year, max_year, (2020, max_year))
filtered = df[df['year'].between(year_range[0], year_range[1])]

st.write(f"Showing {len(filtered)} papers between {year_range[0]} and {year_range[1]}.")

# Publications over time
st.subheader("Publications by Year")
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax, color="teal")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Top Journals
st.subheader("Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Show sample data
st.subheader("Sample Data")
st.dataframe(filtered[['title', 'authors', 'journal', 'publish_time']].head(20))
