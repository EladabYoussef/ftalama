from flask import Blueprint, request, jsonify
from .google_maps import GoogleMapsAPI

api = Blueprint('api', __name__)
google_maps_api = GoogleMapsAPI()

@api.route('/route/safety', methods=['GET'])
def get_route_safety():
    route = request.args.get('route')
    if not route:
        return jsonify({'error': 'Route parameter is required'}), 400
    
    safety_data = google_maps_api.fetch_route_data(route)
    return jsonify(safety_data)

@api.route('/infrastructure/quality', methods=['GET'])
def get_infrastructure_quality():
    location = request.args.get('location')
    if not location:
        return jsonify({'error': 'Location parameter is required'}), 400
    
    quality_data = google_maps_api.assess_infrastructure_quality(location)
    return jsonify(quality_data)