# Driver Safety Assistance System

## Overview
The Driver Safety Assistance System is designed to enhance driver safety by utilizing machine learning to analyze surrounding vehicles, detect speed differences, and alert drivers of potential hazards. The system integrates with the Google Maps API to assess route safety and infrastructure quality, providing real-time feedback to drivers.

## Features
- **Vehicle Detection**: Scans surrounding vehicles to detect speed differences and unexpected speed reductions.
- **Driver Alerts**: Notifies drivers of potential hazards based on detected speed differences.
- **Route Safety Assessment**: Integrates with Google Maps API to evaluate the safety of routes and identify accident hotspots.
- **Infrastructure Quality Check**: Assesses the quality of infrastructure based on data from Google Maps.

## Project Structure
```
driver-safety-assistance-system
├── src
│   ├── app.py                # Main entry point of the application
│   ├── ml
│   │   ├── model.py          # Machine learning model implementation
│   │   ├── train.py          # Model training and data preprocessing
│   │   └── utils.py          # Utility functions for data handling
│   ├── api
│   │   ├── google_maps.py    # Integration with Google Maps API
│   │   └── routes.py         # API request handling for route safety
│   ├── alerts
│   │   └── notifier.py       # Alerting system for driver notifications
│   ├── data
│   │   ├── raw               # Directory for raw data
│   │   └── processed         # Directory for processed data
│   └── tests
│       ├── test_ml.py       # Unit tests for machine learning components
│       ├── test_api.py      # Unit tests for API components
│       └── test_alerts.py    # Unit tests for alerting system
├── requirements.txt          # Project dependencies
├── .env                      # Environment variables
├── .gitignore                # Files to ignore in version control
└── README.md                 # Project documentation
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd driver-safety-assistance-system
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Configure your environment variables in the `.env` file.

## Usage
To run the application, execute the following command:
```
python src/app.py
```

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.