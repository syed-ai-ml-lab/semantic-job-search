# Semantic Job Search Engine

A simple semantic search application that helps users find relevant internships based on natural language descriptions.

Instead of matching only exact keywords, this project uses sentence embeddings and cosine similarity to identify internships with similar meanings.

## Features

- Search internships using natural language.
- Generate text embeddings using Sentence Transformers.
- Compare queries with internship descriptions using cosine similarity.
- Display the top 3 matching internships.
- Simple interactive interface built with Streamlit.

## Technologies Used

- Python
- Sentence Transformers
- Scikit-learn
- NumPy
- Streamlit

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd semantic-job-search
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app.py
```

## How It Works

1. Internship details are converted into text.
2. Sentence Transformers converts the text into numerical embeddings.
3. The user's search query is also converted into an embedding.
4. Cosine similarity measures how closely each internship matches the query.
5. The application displays the top 3 results.

## Dataset

This project currently uses a sample dataset of 30 internship records for demonstration. These are not verified or live job vacancies.

## Learning Outcomes

- Understanding sentence embeddings.
- Using semantic similarity for information retrieval.
- Implementing cosine similarity.
- Building a simple search application with Streamlit.