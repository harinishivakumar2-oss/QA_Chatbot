import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


documents = []


folder = "IR_Dataset"


# Load all text files
for file in os.listdir(folder):

    path = os.path.join(folder, file)

    with open(path, "r", encoding="utf-8") as f:
        documents.append(f.read())




def ir_answer(question):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        documents + [question]
    )

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )

    best_index = similarity.argmax()

    score = similarity[0][best_index]


    # Confidence check
    if score < 0.15:
        return "Sorry, I could not find relevant information for your question."


    return documents[best_index]