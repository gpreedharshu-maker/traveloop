from flask import Flask, render_template, request, redirect, url_for, session
from groq import Groq

app = Flask(__name__)
app.secret_key = "travel_secret_key"  # required for session

client = Groq(api_key="API_KEY")



# AI Function
def generate_trip(trip_name, destination, days, budget, interests):

    prompt = f"""
    Create a smart travel itinerary.

    Trip Name: {trip_name}
    Destination: {destination}
    Days: {days}
    Budget: {budget}
    Interests: {interests}

    Give response in structured format:
    Trip Summary, Day-wise Plan, Budget, Places, Tips.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a smart travel planner AI."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("ERROR:", e)
        return f"Error: {e}"


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Planner Page (FORM PAGE)
@app.route("/planner", methods=["GET", "POST"])
def planner():

    if request.method == "POST":

        trip_name = request.form.get("trip_name")
        destination = request.form.get("destination")
        days = request.form.get("days")
        budget = request.form.get("budget")
        interests = request.form.get("interests")

        result = generate_trip(
            trip_name,
            destination,
            days,
            budget,
            interests
        )

        # store result for next page
        session["result"] = result

        # redirect to result page
        return redirect(url_for("result"))

    return render_template("planner.html")


# RESULT PAGE (NEW WEBPAGE)
@app.route("/result")
def result():

    result = session.get("result", "No result generated")

    return render_template("result.html", result=result)


# Run app
if __name__ == "__main__":
    app.run(debug=True)