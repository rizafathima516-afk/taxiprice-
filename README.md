# 🚕 TAXIII – Taxi Fare Prediction System

## 📌 Project Overview

**TAXIII** is a Taxi Fare Prediction System that uses Machine Learning to estimate the fare of a taxi based on trip details. The project provides a simple and user-friendly web interface where users can enter their trip information and get an estimated taxi fare instantly.

## 🎯 Objectives

* Predict the estimated taxi fare using Machine Learning.
* Provide a simple and responsive web interface.
* Help users estimate the cost of a taxi trip before travelling.
* Display the predicted fare along with a fare category.

## 🛠️ Technologies Used

* **Frontend:** HTML, CSS, Bootstrap
* **Backend:** Python, Flask
* **Machine Learning:** Trained ML model
* **Libraries:** NumPy, Pickle
* **Template Engine:** Jinja2

## ✨ Features

* 🏠 Home page with taxi services and offers
* 💰 Taxi fare prediction
* 📊 Machine Learning-based prediction
* 🚦 Traffic condition input
* 🌦️ Weather condition input
* 🕐 Time of day selection
* 👥 Passenger count selection
* 🏢 Taxi for Business page
* ℹ️ About page
* 📱 Responsive design using Bootstrap
* 💵 Fare classification as Low, Medium, or High

## 🔄 How the Project Works

1. The user opens the **Predict Fare** page.
2. The user enters details such as:

   * Trip Distance
   * Day of Week
   * Traffic Conditions
   * Weather
   * Base Fare
   * Per KM Rate
   * Per Minute Rate
   * Trip Duration
   * Time of Day
   * Passenger Count
3. The data is submitted to the Flask backend.
4. Flask processes the input values.
5. Categorical values such as traffic, weather, and time of day are converted into numerical features.
6. The processed data is passed to the trained Machine Learning model stored in `price.pkl`.
7. The model predicts the estimated taxi fare.
8. The predicted fare is displayed on the webpage along with its fare category.

## 📂 Project Structure

```text
TAXIII/
│
├── app.py
├── price.pkl
│
├── templates/
│   ├── index.html
│   ├── predict.html
│   ├── business.html
│   └── about.html
│
├── static/
│   └── images/
│       ├── logo.webp
│       ├── pic1.png
│       ├── pic3.avif
│       ├── hy.jpg
│       ├── var.jpg
│       ├── chan.jpg
│       ├── luck.jpg
│       ├── bang.jpg
│       ├── del.jpg
│       ├── ker.jpg
│       ├── off.jpg
│       └── beach.jpg
│
└── README.md
```

## 🧠 Machine Learning Model

The trained model is saved as **`price.pkl`** using Python Pickle.

The model uses trip-related features to predict the taxi fare. Categorical features are converted into numerical values before they are given to the model.

The prediction result is then displayed on the frontend.

## 🎨 Role of Bootstrap

Bootstrap is used to create a responsive and attractive user interface.

It is mainly used for:

* Navigation bars
* Responsive grid layouts
* Buttons
* Forms
* Containers
* Responsive design

This reduces the amount of CSS required and helps the website work well on different screen sizes.

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Open the Project Folder

```bash
cd TAXIII
```

### 3. Install Required Libraries

```bash
pip install flask numpy
```

### 4. Make Sure the Model Exists

Keep the trained `price.pkl` file in the main project folder along with `app.py`.

### 5. Run the Flask Application

```bash
python app.py
```

### 6. Open in Browser

Open the local Flask URL shown in the terminal, usually:

```text
http://127.0.0.1:5000/
```

## 📊 Fare Categories

The application also categorizes the predicted fare:

* **Below ₹2000:** Low Fare
* **₹2000 – ₹6999:** Medium Fare
* **₹7000 and above:** High Fare

## 🔮 Future Enhancements

The project can be further improved by:

* Integrating real-time traffic information.
* Using GPS and live location.
* Integrating map services.
* Adding online taxi booking.
* Using real-time weather data.
* Improving prediction accuracy with larger datasets.

## 👩‍💻 Project Author

**Fathimath Riza**

Computer Science and Engineering

## 📄 License

This project is developed for educational and academic purposes.
