from flask import Flask, request, render_template
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences

app = Flask(__name__)

# Charger ton modèle CNN entraîné
model = tf.keras.models.load_model("model_cnn.keras")
tokenizer = tf.keras.preprocessing.text.Tokenizer(num_words=5000)

def predict_sentiment(text):
    seq = tokenizer.texts_to_sequences([text])
    pad = pad_sequences(seq, maxlen=100)
    pred = model.predict(pad)[0][0]
    return "Positif" if pred >= 0.5 else "Négatif"

@app.route("/", methods=["GET","POST"])
def home():
    prediction = None
    if request.method == "POST":
        text = request.form["review"]
        prediction = predict_sentiment(text)
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
