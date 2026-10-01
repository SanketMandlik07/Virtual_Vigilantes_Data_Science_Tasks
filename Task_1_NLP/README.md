# Task 1 - Natural Language Processing on Text Data

## Virtual Vigilantes Data Science Internship

### Objective

The objective of this task is to perform Natural Language Processing (NLP) on text data and identify useful information from job descriptions.

### Dataset

The dataset contains job titles and job descriptions for different technical roles.

Some of the job roles included are:

- Python Developer
- Data Analyst
- Java Developer
- Web Developer
- Data Scientist
- Machine Learning Engineer
- Software Developer
- Business Analyst
- Database Developer
- Frontend Developer

### Technologies Used

- Python
- Pandas
- NLTK
- TextBlob
- Scikit-learn
- Matplotlib

### NLP Techniques Used

1. Tokenization
2. Stop-word removal
3. Lemmatization
4. Word frequency analysis
5. Sentiment analysis
6. Topic modeling using LDA

### Results

The most common words found in the job descriptions include:

- skill
- required
- SQL
- Python
- Git
- data
- development

The sentiment analysis classified all 10 job descriptions as Neutral.

Three topics were identified using LDA:

- Topic 1: SQL, skills, required, data, Git
- Topic 2: Python, SQL, required, skills, learning
- Topic 3: Git, design, development, skills, required

### Visualizations

#### Most Common Words

![Most Common Words](screenshots/common_words.png)

#### Sentiment Analysis

![Sentiment Analysis](screenshots/sentiment.png)

### How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
