from flask import Flask, render_template, request
import pickle

trained_model = pickle.load(open('lr_model.pkl', "rb"))

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def predict_price():
    if request.method == "GET":
        print("GET req recvd - predict price view executed")
        return render_template("user_input.html")

    elif request.method == "POST":
        size = int(request.form["size"])
        bedroms = int(request.form["bedrooms"])
        bathrooms = int(request.form["bathrooms"])
        age = int(request.form["age"])
        distance = int(request.form["distance"])

        pred_price_arr = trained_model.predict([[size, bedroms, bathrooms, age, distance]])
        pred_price = pred_price_arr[0]
        pred_price = round(pred_price, 2)

        print(f"POST req recvd - predict price view executed,{pred_price}")
        return render_template("result.html", prediction=pred_price)

if __name__ == "__main__":
    app.run(debug=True)