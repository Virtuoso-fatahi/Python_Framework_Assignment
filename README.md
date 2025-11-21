# COVID-19 Research Analysis

A comprehensive Python data science project that analyzes COVID-19 research publications from the CORD-19 dataset. This project demonstrates the complete data pipeline from raw data loading through interactive visualization.

## 📋 Overview

This project performs end-to-end analysis of COVID-19 research papers including:
- **Data Loading & Exploration** - Understanding dataset structure and quality
- **Data Cleaning & Preparation** - Handling missing values and feature engineering
- **Statistical Analysis** - Identifying trends and patterns in COVID-19 research
- **Interactive Dashboard** - Streamlit web app for real-time data exploration

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone or download the project files**
```bash
cd c:\Users\MonAMI\Desktop\PLP\WK8Ass\Python\Framework_Assignment
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Install required dependencies**
```bash
pip install pandas matplotlib seaborn wordcloud streamlit
```

## 📥 Getting the COVID-19 Dataset

### Option 1: Download from Kaggle (Recommended)

1. Visit [Kaggle CORD-19 Dataset](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge)
2. Create a Kaggle account (free)
3. Click the **Download** button
4. Extract the downloaded ZIP file
5. Locate **metadata.csv** (typically 1-2 GB file)
6. Copy `metadata.csv` to your project folder:
```
c:\Users\MonAMI\Desktop\PLP\WK8Ass\Python\Framework_Assignment\metadata.csv
```

### Option 2: Download from Allen Institute

1. Visit [CORD-19 Official Repository](https://github.com/allenai/cord-19)
2. Follow their download instructions
3. Extract `metadata.csv`
4. Place in project folder

### Option 3: Use Kaggle CLI (Advanced)

If you have Kaggle CLI installed:
```bash
kaggle datasets download -d allen-institute-for-ai/CORD-19-research-challenge
unzip CORD-19-research-challenge.zip
```

### ⚠️ File Size Warning
- `metadata.csv` is approximately **1-2 GB**
- Ensure you have sufficient disk space
- First run may take 2-5 minutes to load and process

## 📁 Project Structure

```
COVID-19 Analysis/
├── README.md                          # This file
├── COVID19.py                         # Main analysis script
├── FINDINGS_REPORT.md                 # Detailed analysis findings
├── metadata.csv                       # CORD-19 dataset (download separately)
├── metadata_cleaned.csv               # Cleaned dataset (auto-generated)
└── requirements.txt                   # Dependencies list
```

## 🎯 How to Run

### Option 1: Run Full Analysis Script
```bash
python COVID19.py
```

This will:
- Load the metadata.csv file
- Display initial data exploration
- Clean and prepare the data
- Generate statistical analyses
- Create visualizations
- Save cleaned data to `metadata_cleaned.csv`

### Option 2: Run Interactive Dashboard (Streamlit)
```bash
streamlit run COVID19.py
```

This launches an interactive web app at `http://localhost:8501` with:
- 📈 Overview tab - Key metrics and summary statistics
- 📅 Trends tab - Publication trends over time
- 📖 Journals tab - Top publishing journals
- 📝 Words tab - Word frequency and word cloud
- 🔍 Data Sample tab - Browse and download filtered data

### Option 3: Run in Jupyter Notebook
```bash
jupyter notebook
# Then open and run COVID19.py in a notebook cell
```

## 📊 Project Components

### Part 1: Data Loading & Exploration
- Loads metadata.csv using pandas
- Displays dataset dimensions and structure
- Identifies data types and missing values
- Generates basic statistics
- Creates initial visualization of publications by year

**Output:** Console output showing dataset overview

### Part 2: Data Cleaning & Preparation
- Analyzes missing value patterns
- Removes rows with critical missing values
- Fills non-critical missing values with defaults
- Converts dates to datetime format
- Creates new features:
  - `publish_year` - Publication year
  - `publish_month` - Publication month
  - `abstract_word_count` - Number of words in abstract
  - `title_word_count` - Number of words in title

**Output:** `metadata_cleaned.csv` (cleaned dataset for analysis)

### Part 3: Analysis & Visualization
- **Publication Trends** - Line chart showing publications over time
- **Top Journals** - Bar chart of top 20 publishing journals
- **Word Frequency** - Analysis of most common words in titles
- **Word Cloud** - Visual representation of title keywords
- **Source Distribution** - Chart of paper sources

**Output:** Interactive visualizations displayed in console/browser

### Part 4: Interactive Dashboard (Streamlit)
Features:
- **Filters:** Year range slider, adjustable top items selector
- **Tabs:** Overview, Trends, Journals, Words, Data Sample
- **Metrics:** Total publications, unique journals, average abstract length
- **Export:** Download filtered data as CSV

**Access:** `http://localhost:8501` when running Streamlit

### Part 5: Documentation
- Comprehensive code comments
- Detailed findings report
- Analysis summary and insights
- Recommendations for further study

## 🔍 Key Features

### Data Processing
```python
# Load data with proper type inference
data = pd.read_csv('metadata.csv', low_memory=False)

# Clean dataset
data_cleaned = data.dropna(subset=['title', 'abstract', 'publish_time'])
```

### Analysis Capabilities
- Publication trend analysis
- Journal ranking and comparison
- Text mining and word frequency
- Word cloud generation
- Time-series visualization
- Data filtering and export

### Interactive Features
- Year range filtering
- Customizable visualization parameters
- Data sample viewing
- CSV export functionality
- Real-time dashboard updates

## 📈 Sample Output

### Console Output Example:
```
======================================================================
PART 1: DATA LOADING AND BASIC EXPLORATION
======================================================================

(2000000, 21)
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 2000000 entries, 0 to 1999999
Data columns (total 21 columns):
...
```

### Visualizations Generated:
1. **Publications by Year** - Line chart showing research volume over time
2. **Top 20 Journals** - Horizontal bar chart
3. **Top Words** - Word frequency bar chart
4. **Word Cloud** - Visual word frequency display
5. **Publication Trends** - Time series analysis

## 🛠️ Troubleshooting

### Issue: FileNotFoundError: metadata.csv not found
**Solution:** Ensure `metadata.csv` is in the same folder as `COVID19.py`
```bash
# Check file location
dir c:\Users\MonAMI\Desktop\PLP\WK8Ass\Python\Framework_Assignment\
```

### Issue: Memory Error / Out of RAM
**Solution:** Use a smaller sample of the data
```python
# In COVID19.py, modify load line:
data = pd.read_csv('metadata.csv', low_memory=False, nrows=100000)
```

### Issue: DtypeWarning about mixed types
**Solution:** Already handled with `low_memory=False` parameter - this is normal

### Issue: Streamlit not found
**Solution:** Install Streamlit
```bash
pip install streamlit
```

### Issue: WordCloud generation fails
**Solution:** Install python-wordcloud
```bash
pip install python-wordcloud
```

## 📚 Dependencies

| Package | Purpose |
|---------|---------|
| pandas | Data manipulation and analysis |
| matplotlib | Creating static visualizations |
| seaborn | Statistical data visualization |
| wordcloud | Generating word clouds |
| streamlit | Interactive web dashboard |

**Install all at once:**
```bash
pip install -r requirements.txt
```

## 📖 Usage Examples

### Example 1: Filter data by year range
```python
filtered = data_cleaned[(data_cleaned['publish_year'] >= 2020) & 
                        (data_cleaned['publish_year'] <= 2021)]
```

### Example 2: Get top journals
```python
top_journals = data_cleaned['journal'].value_counts().head(20)
print(top_journals)
```

### Example 3: Analyze abstracts
```python
avg_length = data_cleaned['abstract_word_count'].mean()
print(f"Average abstract length: {avg_length} words")
```

## 📊 Analysis Results

The analysis reveals:
- **Publication Volume:** [COVID-19 research trends over years]
- **Top Journals:** [Leading publishers in COVID-19 research]
- **Research Topics:** [Most discussed topics and keywords]
- **Data Quality:** [Dataset completeness and coverage]

See `FINDINGS_REPORT.md` for detailed analysis results.

## 🔄 Workflow

```
1. Run COVID19.py → Generate analysis & cleaned dataset
                  ↓
2. Review console output and visualizations
                  ↓
3. Run Streamlit dashboard → Interactive exploration
                  ↓
4. Export filtered data → Further analysis
```

## 💡 Tips for Success

1. **First Run:** Allow 5-10 minutes for initial processing
2. **Memory:** Close other applications to free up RAM
3. **Dashboard:** Use Streamlit for interactive exploration
4. **Export:** Download filtered data for Excel analysis
5. **Comments:** Read code comments for detailed explanations

## 📝 Output Files

| File | Description | Generated By |
|------|-------------|--------------|
| metadata_cleaned.csv | Cleaned dataset | COVID19.py Part 2 |
| Console output | Analysis results | COVID19.py Part 3 |
| Visualizations | Charts and graphs | COVID19.py Part 3 |
| CSV export | Filtered data download | Streamlit dashboard |

## 🎓 Learning Objectives

This project teaches:
- ✅ Data loading and exploration with pandas
- ✅ Data cleaning and feature engineering
- ✅ Statistical analysis and visualization
- ✅ Text analysis and word processing
- ✅ Building interactive web applications
- ✅ Time-series analysis
- ✅ Best practices in data documentation

## 📞 Support & Resources

- **Pandas Documentation:** https://pandas.pydata.org/docs/
- **Matplotlib Guide:** https://matplotlib.org/
- **Streamlit Docs:** https://docs.streamlit.io/
- **CORD-19 Dataset:** https://github.com/allenai/cord-19

## 📄 License

This project is for educational purposes as part of WK8 Assignment - Python Framework.

## ✅ Checklist

Before running, ensure:
- [ ] Python 3.7+ installed
- [ ] Dependencies installed via pip
- [ ] metadata.csv downloaded and placed in project folder
- [ ] Sufficient disk space (at least 5GB)
- [ ] At least 4GB RAM available

## 🎉 Next Steps

1. **Run the analysis:** `python COVID19.py`
2. **Launch dashboard:** `streamlit run COVID19.py`
3. **Explore data:** Use interactive filters and visualizations
4. **Review findings:** Read `FINDINGS_REPORT.md`
5. **Extend analysis:** Modify code for additional insights

---

**Last Updated:** November 21, 2025  
**Author:** Fatahi Showunmi  
**Course:** PLP - WK8 Assignment  
**Assignment:** Python Framework Assignment