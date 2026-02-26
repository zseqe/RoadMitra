import pickle

# Load trained model
with open("civic_model.pkl", "rb") as f:
    model = pickle.load(f)

# Load TF-IDF vectorizer
with open("tfidf_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Load label encoder
with open("label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)


while True:
    complaint = input("\nEnter civic complaint (or type 'exit' to quit): ")

    if complaint.lower() == "exit":
        break

    complaint_vector = vectorizer.transform([complaint])
    prediction = model.predict(complaint_vector)

    department = label_encoder.inverse_transform(prediction)[0]

    print("Predicted Department:", department)