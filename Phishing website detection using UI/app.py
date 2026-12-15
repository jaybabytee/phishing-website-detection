import os
import pickle
from functools import lru_cache

from flask import Flask, render_template, request

import inputScript

app = Flask(__name__)


@lru_cache(maxsize=1)
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), "stack_fish.pkl")
    with open(model_path, "rb") as model_file:
        return pickle.load(model_file)

@app.route('/')
def index():
    return render_template("home.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/getURL',methods=['GET','POST'])
def getURL():
    if request.method == 'POST':
        url = request.form['url']
        print(url)
        URLfeatures = inputScript.main(url)
        try:
            predicted_value = int(load_model().predict([URLfeatures])[0])
        except Exception:
            app.logger.exception("Local phishing model prediction failed")
            return render_template(
                "home.html",
                error="Prediction is temporarily unavailable. Please try again later.",
            )

        print(predicted_value)
        if predicted_value == 1:
            value = "Legitimate"
            return render_template("home.html",error=value)
        if predicted_value == -1:
            value = "Phishing"
            return render_template("home.html",error=value)
 
        #RFmodel = pickle.load(open('stack_fish.pkl', 'rb'))
        #predicted_value = RFmodel.predict(data)
         
         

if __name__ == "__main__":
    app.run(debug=True)

