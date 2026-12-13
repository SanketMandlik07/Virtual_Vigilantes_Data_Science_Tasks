# Task 1 - Natural Language Processing on Text Data
# Virtual Vigilantes Data Science Internship

import pandas as pd
import re
import nltk
import matplotlib.pyplot as plt

from collections import Counter
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from textblob import TextBlob
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

# Download required NLTK data (run once if needed)
nltk.download("punkt")
nltk.download("punkt_tab")  # Required by newer NLTK releases
nltk.download("stopwords")
nltk.download("wordnet")

# Read dataset
df = pd.read_csv("jobs.csv")

print("First 5 records:")
print(df.head())

# Text preprocessing
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    words = word_tokenize(text)

    words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return words

df["tokens"] = df["Job_Description"].apply(clean_text)

print("\nTokenized text:")
print(df[["Job_Title", "tokens"]].head())

# Count common words
all_words = []

for words in df["tokens"]:
    all_words.extend(words)

word_count = Counter(all_words)
common_words = word_count.most_common(10)

print("\nMost common words:")
for word, count in common_words:
    print(word, ":", count)

# Plot common words
words = [item[0] for item in common_words]
counts = [item[1] for item in common_words]

plt.figure(figsize=(10, 5))
plt.bar(words, counts)
plt.title("Most Common Words in Job Descriptions")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Sentiment analysis
def get_sentiment(text):
    score = TextBlob(text).sentiment.polarity

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Job_Description"].apply(get_sentiment)

print("\nSentiment results:")
print(df[["Job_Title", "Sentiment"]])

sentiment_count = df["Sentiment"].value_counts()

plt.figure(figsize=(6, 4))
sentiment_count.plot(kind="bar")
plt.title("Sentiment of Job Descriptions")
plt.xlabel("Sentiment")
plt.ylabel("Number of Job Descriptions")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Topic modeling using LDA
vectorizer = CountVectorizer(
    stop_words="english",
    max_features=50
)

document_matrix = vectorizer.fit_transform(df["Job_Description"])

lda = LatentDirichletAllocation(
    n_components=3,
    random_state=42
)

lda.fit(document_matrix)

words = vectorizer.get_feature_names_out()

print("\nTopics found in the dataset:")

for topic_number, topic in enumerate(lda.components_):
    top_words = [
        words[i]
        for i in topic.argsort()[-5:][::-1]
    ]

    print("Topic", topic_number + 1, ":", ", ".join(top_words))

print("\nNLP analysis completed.")
