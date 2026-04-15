from flask import Flask, render_template, request

app = Flask(__name__)

# Disease database
disease_db = {
    "diabetes": {
        "description": "A chronic disease affecting blood sugar levels.",
        "symptoms": "Frequent urination, thirst, fatigue",
        "treatment": "Insulin, diet, exercise"
    },
    "malaria": {
        "description": "Mosquito-borne infectious disease.",
        "symptoms": "Fever, chills, sweating",
        "treatment": "Antimalarial drugs"
    },
    "dengue": {
        "description": "Viral infection spread by mosquitoes.",
        "symptoms": "High fever, headache, joint pain",
        "treatment": "Fluids, rest"
    },
    "cancer": {
        "description": "Uncontrolled growth of abnormal cells.",
        "symptoms": "Weight loss, fatigue, lumps",
        "treatment": "Chemotherapy, radiation"
    },
    "asthma": {
        "description": "Respiratory condition affecting airways.",
        "symptoms": "Shortness of breath, wheezing",
        "treatment": "Inhalers, medication"
    }
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.form['disease'].lower().strip()
    results = {}

    # Partial search
    for disease, info in disease_db.items():
        if query in disease:
            results[disease] = info

    return render_template('result.html', query=query, results=results)

if __name__ == '__main__':
    app.run(debug=True)