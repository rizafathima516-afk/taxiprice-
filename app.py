# app.py

from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# LOAD MODEL
model = pickle.load(open('price.pkl', 'rb'))


# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# PREDICT PAGE
@app.route('/predictpage')
def predictpage():
    return render_template('predict.html')


# BUSINESS PAGE
@app.route('/business')
def business():
    return render_template('business.html')


# ABOUT PAGE
@app.route('/about')
def about():
    return render_template('about.html')


# PREDICTION
@app.route('/predict', methods=['POST'])
def predict():

    try:

        Trip_Distance_km = float(request.form['Trip_Distance_km'])

        Day_of_Week = int(request.form['Day_of_Week'])

        Traffic_Conditions = int(request.form['Traffic_Conditions'])

        Weather = int(request.form['Weather'])

        Base_Fare = float(request.form['Base_Fare'])

        Per_Km_Rate = float(request.form['Per_Km_Rate'])

        Per_Minute_Rate = float(request.form['Per_Minute_Rate'])

        Trip_Duration_Minutes = float(
            request.form['Trip_Duration_Minutes']
        )

        Time_of_Day = int(request.form['Time_of_Day'])

        Passenger_Count = int(request.form['Passenger_Count'])


        # TIME OF DAY ENCODING

        Time_of_Day_Afternoon = 1 if Time_of_Day == 1 else 0
        Time_of_Day_Evening = 1 if Time_of_Day == 2 else 0
        Time_of_Day_Morning = 1 if Time_of_Day == 0 else 0
        Time_of_Day_Night = 1 if Time_of_Day == 3 else 0


        # TRAFFIC ENCODING

        Traffic_Low = 1 if Traffic_Conditions == 0 else 0
        Traffic_Medium = 1 if Traffic_Conditions == 1 else 0
        Traffic_High = 1 if Traffic_Conditions == 2 else 0


        # WEATHER ENCODING

        Weather_Sunny = 1 if Weather == 0 else 0
        Weather_Rainy = 1 if Weather == 1 else 0
        Weather_Cloudy = 1 if Weather == 2 else 0


        # FINAL 16 FEATURES

        features = np.array([[
            Trip_Distance_km,
            Day_of_Week,
            Base_Fare,
            Per_Km_Rate,
            Per_Minute_Rate,
            Trip_Duration_Minutes,
            Passenger_Count,

            Time_of_Day_Afternoon,
            Time_of_Day_Evening,
            Time_of_Day_Morning,
            Time_of_Day_Night,

            Traffic_Low,
            Traffic_Medium,
            Traffic_High,

            Weather_Sunny,
            Weather_Rainy
        ]])


        prediction = model.predict(features)

        output = round(prediction[0], 2)

          # FARE CATEGORY

        if output < 2000:
            level = "Low Fare"

        elif output < 7000:
            level = "Medium Fare"

        else:
            level = "High Fare"

        return render_template(
            'predict.html',
            prediction_text=f'Estimated Taxi Fare : ₹ {output}',fare_level=level
        )

    except Exception as e:

        return render_template(
            'predict.html',
            prediction_text=f'Error : {str(e)}'
        )


if __name__ == "__main__":
    app.run(debug=True)
    

    