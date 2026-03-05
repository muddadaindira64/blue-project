from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

db = mysql.connector.connect(
host="localhost",
user="root",
password="Indira@50",
database="slot_booking"
)

@app.route("/")
def home():
    return "Slot Booking API Running"


@app.route("/book", methods=["POST"])
def book_slot():

  data=request.json
  name=data["name"]
  email=data["email"]
  slot=data["slot_time"]
  cursor=db.cursor()
  query="INSERT INTO booking(name,email,slot_time) VALUES(%s,%s,%s)"
  cursor.execute(query,(name,email,slot))
  db.commit()
  return jsonify({"message":"Slot Booked Successfully"})


@app.route("/bookings", methods=["GET"])
def get_bookings():
   cursor=db.cursor(dictionary=True)
   cursor.execute("SELECT * FROM booking")
   data=cursor.fetchall()
   return jsonify(data)


if __name__=="__main__":
   app.run(debug=True)