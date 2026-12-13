# Task 1 — Natural Language Processing on Text Data

**Program:** Virtual Vigilantes Data Science Internship

## Objective

Explore a small set of job descriptions with basic NLP techniques: tokenization, stop-word removal, lemmatization, word-frequency analysis, sentiment polarity, and Latent Dirichlet Allocation (LDA) topic exploration.

## Dataset and limitations

- File: `jobs.csv`
- Size: 10 example job descriptions with job titles.
- This is a small illustrative practice dataset, not a representative sample of the job market.
- Sentiment polarity from TextBlob is a simple general-purpose lexicon score. It does not measure job quality, employer reputation, or candidate suitability.
- LDA topics from only 10 documents are highly exploratory and should not be treated as stable findings.

## Technologies

Python, Pandas, NLTK, TextBlob, scikit-learn, and Matplotlib.

## Workflow

1. Load the CSV file.
2. Normalize text, remove punctuation and English stop words, tokenize, and lemmatize.
3. Count frequent terms across descriptions.
4. Calculate TextBlob sentiment polarity and group descriptions as positive, negative, or neutral.
5. Fit a three-topic LDA model and display the top terms for each topic.

## Screenshots

![Most common words](screenshots/common_words.png.png)

![NLP output](screenshots/nlp_output.png.png)

![Sentiment analysis](screenshots/sentiment.png.png)

## Run locally

From this folder, run:

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python nlp_analysis.py
```

The script downloads the NLTK tokenizer, stop-word, and WordNet resources on first run. An internet connection may be required for these downloads.

## Interpretation

Treat the word counts, sentiment labels, and LDA topics as practice outputs from this small dataset. More documents, a representative sampling strategy, domain-specific validation, and human review would be required for meaningful job-market conclusions.
