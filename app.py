from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)

responses = {
    "How can I prevent cancer?": "To prevent cancer, maintain a healthy diet, avoid smoking, exercise regularly, and get regular screenings.",
    "What are early symptoms of cancer?": "Early symptoms vary, but common signs include lumps, unusual bleeding, unexplained weight loss, and persistent fatigue.",
    "Does smoking cause cancer?": "Yes, smoking is a major cause of lung cancer and increases the risk of several other cancers.",
    "Can cancer be cured?": "Some cancers can be cured if detected early. Treatments include surgery, chemotherapy, and radiation therapy.",
    "What are the risk factors for cancer?": "Risk factors include smoking, obesity, alcohol, genetic predisposition, and exposure to radiation or harmful chemicals.",
    "What foods help reduce cancer risk?": "Foods rich in antioxidants like fruits, vegetables, and whole grains help reduce cancer risk.",
    "How often should I get screened for cancer?": "It depends on your age and risk factors. Consult your doctor for recommended screening schedules."
}

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    query = data.get("query", "")
    response = responses.get(query, "I'm not sure about that. Please contact a medical professional for guidance.")
    return jsonify({"response": response})

try:
    model = pickle.load(open("cancer_model.pkl", "rb"))
except:
    model = None

@app.route("/predict", methods=["POST"])
def predict():
    if not model:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.get_json()
    features = [
        data.get("age", 0),
        data.get("gender", 0),
        data.get("bmi", 0),
        data.get("smoking", 0),
        data.get("genetic_risk", 0),
        data.get("physical_activity", 0),
        data.get("alcohol_intake", 0),
        data.get("cancer_history", 0)
    ]
    prediction = model.predict([features])[0]
    result = "High Risk of Cancer" if prediction == 1 else "Low Risk of Cancer"
    return jsonify({"prediction": result})

if __name__ == "__main__":
    app.run(debug=True)
