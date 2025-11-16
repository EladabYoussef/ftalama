from flask import Flask, request, jsonify
from ml.model import MLModel
from api.google_maps import GoogleMapsAPI
from alerts.notifier import Notifier

app = Flask(__name__)

# Initialize the machine learning model
ml_model = MLModel()
ml_model.load_model()

# Initialize the Google Maps API
google_maps_api = GoogleMapsAPI()

# Initialize the notifier for alerts
notifier = Notifier()

@app.route('/check_speed', methods=['POST'])
def check_speed():
    data = request.json
    vehicle_speed = data.get('vehicle_speed')
    surrounding_speeds = data.get('surrounding_speeds')

    speed_difference = ml_model.predict(vehicle_speed, surrounding_speeds)
    
    if speed_difference > threshold:  # Define a threshold for speed difference
        notifier.send_alert(f"Speed difference detected: {speed_difference} km/h")
    
    return jsonify({'speed_difference': speed_difference})

@app.route('/assess_route', methods=['GET'])
def assess_route():
    start_location = request.args.get('start')
    end_location = request.args.get('end')

    route_data = google_maps_api.fetch_route_data(start_location, end_location)
    safety_assessment = google_maps_api.assess_route_safety(route_data)

    return jsonify(safety_assessment)

if __name__ == '__main__':
    app.run(debug=True)