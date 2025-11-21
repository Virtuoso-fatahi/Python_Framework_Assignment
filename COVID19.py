# Part 1 - Data Loading and Basic Exploration

# Load the data
import pandas as pd
data = pd.read_csv('metadata.csv', low_memory=False, nrows=100)

# Display the first few rows of the dataset
print(data.shape)
print(data.info())
print(data.head(10))

# Check for missing values
missing_values = data.isnull().sum()
print(missing_values)

# Basic Stattistics
print(data.describe())

# Simple visualization
import matplotlib.pyplot as plt
data['year'] = pd.to_datetime(data['publish_time']).dt.year
year_counts = data['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.show()

# Part 2 - Data Cleaning and Preparation

# Handle missing data
print("\n--- Misisng Values Summary ---")
missing_percent = (missing_values / len(data)) * 100
missing_data = pd.DataFrame({'Missing Values': missing_values, 'Percentage': missing_percent})
print(missing_data[missing_data['Missing Values'] > 0])

# Remove rows where critical columns are missing
data_cleaned = data.dropna(subset=['title', 'abstract', 'publish_time'])
print(f"Data shape after removing missing critical values: {data.shape}")
print(f"\nRows removed: {len(data) - len(data_cleaned)}")

# Fill missing values for non-critical columns
data_cleaned['journal'] = data_cleaned['journal'].fillna('Unknown')
data_cleaned['authors'] = data_cleaned['authors'].fillna('Unknown')

# Convert date columns to datetime
data_cleaned['publish_time'] = pd.to_datetime(data_cleaned['publish_time'], errors='coerce')

# Extract year and month for time-based analysis
data_cleaned['publish_year'] = data_cleaned['publish_time'].dt.year
data_cleaned['publish_month'] = data_cleaned['publish_time'].dt.month

# Create abstract word count column
# data_cleaned['abstract_word_count'] = data_cleaned['abstract'].apply(lambda x: len(str(x).split()))
data_cleaned['abstract_word_count'] = data_cleaned['abstract'].str.split().str.len()

# Create title word count column
data_cleaned['title_word_count'] = data_cleaned['title'].str.split().str.len()

print("\n--- Data after Cleaning ---")
print(f"Original Data Shape: {data.shape}")
print(f"Cleaned Data Shape: {data_cleaned.shape}")
print(data_cleaned.head())

# Save cleaned data to a new CSV file
data_cleaned.to_csv('metadata_cleaned.csv', index=False)
print("\nCleaned data saved to 'metadata_cleaned.csv'")


# Part 3 - Data Analysis and Visualization

import re
from collections import Counter
import seaborn as sns
from wordcloud import WordCloud, STOPWORDS

# If data_cleaned isn't in memory, load cleaned file
if 'data_cleaned' not in globals():
    data_cleaned = pd.read_csv('metadata_cleaned.csv', parse_dates=['publish_time'], low_memory=False)
    # create publish_year if missing
    if 'publish_year' not in data_cleaned.columns and 'publish_time' in data_cleaned.columns:
        data_cleaned['publish_year'] = pd.to_datetime(data_cleaned['publish_time'], errors='coerce').dt.year

# 1) Count papers by publication year
pubs_by_year = data_cleaned['publish_year'].value_counts().sort_index()
print("Publications by year:\n", pubs_by_year)

# Plot number of publications over time
plt.figure(figsize=(10,5))
sns.lineplot(x=pubs_by_year.index, y=pubs_by_year.values, marker='o')
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.tight_layout()
plt.show()

# 2) Identify top journals publishing COVID-19 research
if 'journal' in data_cleaned.columns:
    top_journals = data_cleaned['journal'].fillna('Unknown').value_counts().head(20)
    print("Top journals:\n", top_journals)

    plt.figure(figsize=(12,6))
    sns.barplot(x=top_journals.values, y=top_journals.index)
    plt.title('Top 20 Journals by Publication Count')
    plt.xlabel('Count')
    plt.ylabel('Journal')
    plt.tight_layout()
    plt.show()
else:
    print("Column 'journal' not found.")

# 3) Most frequent words in titles (simple word frequency)
titles = data_cleaned['title'].dropna().astype(str).str.lower()
titles_clean = titles.str.replace(r'[^\w\s]', ' ', regex=True)
words = titles_clean.str.split().explode()
# remove stopwords and short tokens
filtered = words[~words.isin(STOPWORDS)]
filtered = filtered[filtered.str.len() > 2]
top_title_words = filtered.value_counts().head(30)
print("Top words in titles:\n", top_title_words)

# Word cloud of titles
wc = WordCloud(width=800, height=400, background_color='white',
               stopwords=STOPWORDS).generate(' '.join(titles_clean.tolist()))
plt.figure(figsize=(12,6))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.show()

# 4) Distribution of paper counts by source (column may be 'source_x' or 'source')
source_col = None
for col_candidate in ['source_x', 'source', 'publishers', 'host_venue']:
    if col_candidate in data_cleaned.columns:
        source_col = col_candidate
        break

if source_col:
    source_counts = data_cleaned[source_col].fillna('Unknown').value_counts().head(20)
    print(f"Top sources ({source_col}):\n", source_counts)
    plt.figure(figsize=(10,6))
    sns.barplot(x=source_counts.values, y=source_counts.index)
    plt.title(f'Top 20 Sources ({source_col})')
    plt.xlabel('Count')
    plt.ylabel('Source')
    plt.tight_layout()
    plt.show()
else:
    print("No obvious source column found (checked: source_x, source, publishers, host_venue).")

# Part 4 - Streamlit App for Interactive Exploration
import streamlit as st

# Set page configuration
st.set_page_config(page_title="COVID-19 Research Analysis", layout="wide")

# App title and description
st.title("📊 COVID-19 Research Analysis Dashboard")
st.markdown("""This interactive dashboard analyzes COVID-19 research publications from the CORD-19 dataset.
Explore publication trends, top journals, and key research topics.
""")
st.write("Simple exploration of COVID-19 research papers")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv('metadata_cleaned.csv', parse_dates=['publish_time'], low_memory=False)

data_cleaned = load_data()

# Sidebar - Interactive widgets
st.sidebar.header("⚙️ Filters & Options")

# Year range slider
min_year = int(data_cleaned['publish_year'].min())
max_year = int(data_cleaned['publish_year'].max())
year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (min_year, max_year))

# Filter data by year
filtered_data = data_cleaned[(data_cleaned['publish_year'] >= year_range[0]) & 
                             (data_cleaned['publish_year'] <= year_range[1])]

# Number of top items dropdown
top_n = st.sidebar.selectbox("Number of Top Items to Display", [5, 10, 15, 20, 25])

st.sidebar.markdown("---")

# Main content - Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Overview", "📅 Trends", "📖 Journals", "📝 Words", "🔍 Data Sample"])

# TAB 1: Overview
with tab1:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Publications", len(filtered_data))
    with col2:
        st.metric("Unique Journals", filtered_data['journal'].nunique())
    with col3:
        st.metric("Avg Abstract Length", round(filtered_data['abstract_word_count'].mean()))
    with col4:
        st.metric("Years Covered", f"{year_range[0]}-{year_range[1]}")

# TAB 2: Publication Trends Over Time
with tab2:
    st.subheader("Publications Over Time")
    pubs_by_year = filtered_data['publish_year'].value_counts().sort_index()
    
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.lineplot(x=pubs_by_year.index, y=pubs_by_year.values, marker='o', ax=ax)
    ax.set_title('Number of Publications by Year')
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of Publications')
    st.pyplot(fig)

# TAB 3: Top Journals
with tab3:
    st.subheader(f"Top {top_n} Journals")
    
    if 'journal' in filtered_data.columns:
        top_journals = filtered_data['journal'].fillna('Unknown').value_counts().head(top_n)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
        ax.set_title(f'Top {top_n} Journals by Publication Count')
        ax.set_xlabel('Number of Publications')
        ax.set_ylabel('Journal')
        st.pyplot(fig)
        
        st.dataframe(top_journals.reset_index().rename(columns={'index': 'Journal', 'journal': 'Count'}))
    else:
        st.warning("Journal column not found in dataset.")

# TAB 4: Word Frequency & Word Cloud
with tab4:
    st.subheader("Most Frequent Words in Titles")
    
    # Word frequency
    titles = filtered_data['title'].dropna().astype(str).str.lower()
    titles_clean = titles.str.replace(r'[^\w\s]', ' ', regex=True)
    words = titles_clean.str.split().explode()
    filtered_words = words[~words.isin(STOPWORDS)]
    filtered_words = filtered_words[filtered_words.str.len() > 2]
    top_title_words = filtered_words.value_counts().head(top_n)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"Top {top_n} Words")
        fig, ax = plt.subplots(figsize=(10, 5))
        top_title_words.plot(kind='barh', ax=ax)
        ax.set_title(f'Top {top_n} Words in Titles')
        ax.set_xlabel('Frequency')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Word Cloud")
        try:
            wc = WordCloud(width=500, height=400, background_color='white',
                          stopwords=STOPWORDS).generate(' '.join(titles_clean.tolist()))
            fig, ax = plt.subplots(figsize=(8, 6))
            ax.imshow(wc, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)
        except Exception as e:
            st.error(f"Could not generate word cloud: {e}")

# TAB 5: Data Sample
with tab5:
    st.subheader("📋 Data Sample")
    
    # Display options
    col1, col2 = st.columns(2)
    
    with col1:
        num_rows = st.number_input("Number of rows to display:", min_value=1, max_value=100, value=10)
    
    with col2:
        show_columns = st.multiselect("Select columns to display:", 
                                      filtered_data.columns.tolist(),
                                      default=['title', 'journal', 'publish_year', 'abstract_word_count'])
    
    st.dataframe(filtered_data[show_columns].head(num_rows), use_container_width=True)
    
    # Download button
    csv = filtered_data.to_csv(index=False)
    st.download_button(
        label="Download filtered data as CSV",
        data=csv,
        file_name="covid19_filtered_data.csv",
        mime="text/csv"
    )

# Footer
st.markdown("---")
st.markdown("*Dashboard created for COVID-19 Research Analysis | Data source: CORD-19 Dataset*")