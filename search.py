
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Internship dataset
dataset = [
    {"title": "AI Engineer Internship", "company": "OpenAI", "skills": "Python, Machine Learning, NLP, LLMs"},
    {"title": "Data Science Internship", "company": "Google", "skills": "Python, Statistics, SQL, Data Analysis"},
    {"title": "Software Engineering Internship", "company": "Microsoft", "skills": "Java, Data Structures, Algorithms"},
    {"title": "Machine Learning Internship", "company": "Amazon", "skills": "Python, TensorFlow, Deep Learning"},
    {"title": "Backend Developer Internship", "company": "Meta", "skills": "Python, Django, REST APIs"},
    {"title": "Data Analyst Internship", "company": "Netflix", "skills": "SQL, Excel, Tableau, Data Visualization"},
    {"title": "Cloud Engineering Internship", "company": "IBM", "skills": "AWS, Docker, Kubernetes"},
    {"title": "Computer Vision Internship", "company": "NVIDIA", "skills": "Python, OpenCV, PyTorch"},
    {"title": "NLP Research Internship", "company": "Adobe", "skills": "Python, NLP, Transformers, Text Processing"},
    {"title": "Generative AI Internship", "company": "Salesforce", "skills": "Python, LLMs, Prompt Engineering, AI"},
    {"title": "Python Developer Internship", "company": "Infosys", "skills": "Python, OOP, SQL, Problem Solving"},
    {"title": "Deep Learning Internship", "company": "Qualcomm", "skills": "Python, Neural Networks, PyTorch"},
    {"title": "Business Intelligence Internship", "company": "Deloitte", "skills": "SQL, Power BI, Excel, Analytics"},
    {"title": "Frontend Developer Internship", "company": "Flipkart", "skills": "HTML, CSS, JavaScript, React"},
    {"title": "Cybersecurity Internship", "company": "Cisco", "skills": "Networking, Python, Security, Linux"},
    {"title": "MLOps Internship", "company": "Databricks", "skills": "Python, MLflow, Docker, Kubernetes"},
    {"title": "Data Engineering Internship", "company": "Uber", "skills": "Python, SQL, Spark, ETL"},
    {"title": "Robotics AI Internship", "company": "Boston Dynamics", "skills": "Python, Robotics, Computer Vision"},
    {"title": "Research Scientist Intern", "company": "Google DeepMind", "skills": "Python, Machine Learning, Research, Deep Learning"},
    {"title": "LLM Application Developer Intern", "company": "Cohere", "skills": "Python, LLMs, NLP, API Integration"},
    {"title": "AI Research Internship", "company": "Anthropic", "skills": "Python, Deep Learning, Neural Networks"},
    {"title": "Mobile App Developer Internship", "company": "Samsung", "skills": "Kotlin, Android, Java"},
    {"title": "Database Developer Internship", "company": "Oracle", "skills": "SQL, PL/SQL, Database Management"},
    {"title": "DevOps Internship", "company": "Red Hat", "skills": "Linux, Docker, Kubernetes, CI/CD"},
    {"title": "Computer Graphics Internship", "company": "Unity", "skills": "C++, Python, Computer Graphics"},
    {"title": "Reinforcement Learning Internship", "company": "Tesla", "skills": "Python, Reinforcement Learning, Deep Learning"},
    {"title": "Big Data Internship", "company": "Cloudera", "skills": "Python, Hadoop, Spark, SQL"},
    {"title": "API Developer Internship", "company": "PayPal", "skills": "Python, REST APIs, FastAPI, SQL"},
    {"title": "AI Automation Internship", "company": "ServiceNow", "skills": "Python, AI, Workflow Automation"},
    {"title": "Predictive Analytics Internship", "company": "Accenture", "skills": "Python, Scikit-learn, Statistics, Machine Learning"}
]


# Convert internship information into text
texts = []

for doc in dataset:
    texts.append(
        f"{doc['title']} {doc['company']} {doc['skills']}"
    )


# Generate embeddings
embeddings = model.encode(texts)

# Store internship details and embeddings
knowledge_base = []

for doc, emb in zip(dataset, embeddings):
    knowledge_base.append({
        "title": doc["title"],
        "company": doc["company"],
        "skills": doc["skills"],
        "embedding": emb
    })


# Search function
def search_jobs(user_input, top_k=3):

    query_embedding = model.encode(user_input)

    scores = []

    for item in knowledge_base:
        similarity = cosine_similarity(
            [item["embedding"]],
            [query_embedding]
        )[0][0]

        scores.append(similarity)

    best_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for i in best_indices:
        results.append({
            "title": knowledge_base[i]["title"],
            "company": knowledge_base[i]["company"],
            "skills": knowledge_base[i]["skills"],
            "similarity": float(scores[i])
        })

    return results
