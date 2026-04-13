from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample training data
logs = [
    "System running normally",
    "Request processed successfully",
    "Database connection failed",
    "High memory usage detected",
    "Disk failure detected"
]

labels = [0, 0, 1, 1, 1]  # 0 = normal, 1 = failure

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(logs)

model = MultinomialNB()
model.fit(X, labels)

def predict(log):
    log_vec = vectorizer.transform([log])
    return model.predict(log_vec)[0]