from flask import Flask, request, render_template
from flask_cors import cross_origin
import pickle
import pandas as pd

app = Flask(__name__)

# Load trained model
model = pickle.load(open("final_model.pkl", "rb"))


@app.route("/")
@cross_origin()
def home():
    return render_template("home.html")


@app.route("/predict", methods=["GET", "POST"])
@cross_origin()
def predict():

    if request.method == "POST":

        # =========================================================
        # DATE OF JOURNEY
        # =========================================================

        Day = int(request.form["Day"])
        Month = int(request.form["Month"])


        # =========================================================
        # TOTAL STOPS
        # =========================================================

        Total_stops = int(request.form["stops"])


        # =========================================================
        # AIRLINE
        # =========================================================

        airline = request.form["airline"]

        # Default values
        Jet_Airways = 0
        IndiGo = 0
        Air_India = 0
        Multiple_carriers = 0
        SpiceJet = 0
        Vistara = 0
        GoAir = 0
        Multiple_carriers_Premium_economy = 0
        Jet_Airways_Business = 0
        Vistara_Premium_economy = 0
        Trujet = 0

        if airline == "Jet Airways":
            Jet_Airways = 1

        elif airline == "IndiGo":
            IndiGo = 1

        elif airline == "Air India":
            Air_India = 1

        elif airline == "Multiple carriers":
            Multiple_carriers = 1

        elif airline == "SpiceJet":
            SpiceJet = 1

        elif airline == "Vistara":
            Vistara = 1

        elif airline == "GoAir":
            GoAir = 1

        elif airline == "Multiple carriers Premium economy":
            Multiple_carriers_Premium_economy = 1

        elif airline == "Jet Airways Business":
            Jet_Airways_Business = 1

        elif airline == "Vistara Premium economy":
            Vistara_Premium_economy = 1

        elif airline == "Trujet":
            Trujet = 1


        # =========================================================
        # SOURCE
        # =========================================================

        Source = request.form["Source"]

        s_Delhi = 0
        s_Kolkata = 0
        s_Mumbai = 0
        s_Chennai = 0

        if Source == "Delhi":
            s_Delhi = 1

        elif Source == "Kolkata":
            s_Kolkata = 1

        elif Source == "Mumbai":
            s_Mumbai = 1

        elif Source == "Chennai":
            s_Chennai = 1


        # =========================================================
        # DESTINATION
        # =========================================================

        Destination = request.form["Destination"]

        d_Cochin = 0
        d_Delhi = 0
        d_New_Delhi = 0
        d_Hyderabad = 0
        d_Kolkata = 0

        if Destination == "Cochin":
            d_Cochin = 1

        elif Destination == "Delhi":
            d_Delhi = 1

        elif Destination == "New_Delhi":
            d_New_Delhi = 1

        elif Destination == "Hyderabad":
            d_Hyderabad = 1

        elif Destination == "Kolkata":
            d_Kolkata = 1


        # =========================================================
        # ADDITIONAL INFORMATION
        # =========================================================

        additional_info = request.form["additional_info"]

        # Default values
        No_Info = 0
        In_flight_meal_not_included = 0
        No_check_in_baggage_included = 0
        One_Short_layover = 0
        One_Long_layover = 0
        Change_airports = 0
        Business_class = 0
        Red_eye_flight = 0
        Two_Long_layover = 0

        if additional_info == "No Info":
            No_Info = 1

        elif additional_info == "In-flight meal_not_included":
            In_flight_meal_not_included = 1

        elif additional_info == "No_check-in_baggage_included":
            No_check_in_baggage_included = 1

        elif additional_info == "1_Short_layover":
            One_Short_layover = 1

        elif additional_info == "1_Long_layover":
            One_Long_layover = 1

        elif additional_info == "Change_airports":
            Change_airports = 1

        elif additional_info == "Business_class":
            Business_class = 1

        elif additional_info == "Red_eye_flight":
            Red_eye_flight = 1

        elif additional_info == "2_Long_layover":
            Two_Long_layover = 1


        # =========================================================
        # MODEL PREDICTION
        # =========================================================

        prediction = model.predict([[
            Total_stops,
            Day,
            Month,

            # Airline
            Air_India,
            GoAir,
            IndiGo,
            Jet_Airways,
            Jet_Airways_Business,
            Multiple_carriers,
            Multiple_carriers_Premium_economy,
            SpiceJet,
            Trujet,
            Vistara,
            Vistara_Premium_economy,

            # Source
            s_Chennai,
            s_Delhi,
            s_Kolkata,
            s_Mumbai,

            # Destination
            d_Cochin,
            d_Delhi,
            d_Hyderabad,
            d_Kolkata,
            d_New_Delhi,

            # Additional Information
            No_Info,
            In_flight_meal_not_included,
            No_check_in_baggage_included,
            One_Short_layover,
            One_Long_layover,
            Change_airports,
            Business_class,
            Red_eye_flight,
            Two_Long_layover
        ]])

        # =========================================================
        # OUTPUT
        # =========================================================

        output = round(float(prediction[0]), 2)

        return render_template(
            "home.html",
            prediction_text="Your Flight price is Rs. {}".format(output)
        )

    return render_template("home.html")


# =============================================================
# RUN FLASK APPLICATION
# =============================================================

if __name__ == "__main__":
    app.run(debug=True)