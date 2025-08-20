# Predictive Maintenance for E-Mobility Vehicles

A comprehensive machine learning project for predicting maintenance needs of electric bikes and scooters using real-world mobility data.

## 🎯 Project Overview

This project aims to develop predictive maintenance models for e-mobility vehicles (e-bikes and e-scooters) using comprehensive datasets collected in real-world conditions around Dublin City University. The goal is to predict when maintenance is needed based on battery performance, usage patterns, and environmental factors.

## 📊 Datasets

The project utilizes the **DualEMobilityData** datasets which include:

### E-Bike Dataset (36 trips)
- **Vehicle**: Electric Trekking Bike T1 (Eleglide)
- **Specifications**: 250W motor, 25 km/h top speed, 450 Wh battery
- **Data Points**: GPS coordinates, battery SOC, speed, altitude, weather, 5 assist levels

### E-Scooter Dataset (30 trips)
- **Vehicle**: Mi Electric Scooter Pro 2 (Xiaomi)
- **Specifications**: 600W motor, 446 Wh battery, 3 speed modes
- **Data Points**: GPS coordinates, battery SOC, speed, altitude, weather

## 🚀 Features

- **Battery Health Prediction**: Predict battery degradation and remaining useful life
- **Energy Consumption Modeling**: Forecast energy usage based on route and conditions
- **Maintenance Scheduling**: Optimize maintenance intervals based on usage patterns
- **Performance Analytics**: Analyze efficiency trends and performance indicators
- **Environmental Impact**: Consider weather and terrain effects on vehicle performance

## 📁 Project Structure

```
Predictive_Maintainance_Project/
├── datasets/                    # Raw and processed datasets
│   ├── DualEMobilityData-datasets/  # Original datasets from GitHub
│   └── DATASET_SUMMARY.md      # Dataset documentation
├── notebooks/                  # Jupyter notebooks for analysis
├── src/                       # Source code
│   ├── data/                  # Data processing modules
│   ├── models/                # Machine learning models
│   ├── features/              # Feature engineering
│   └── utils/                 # Utility functions
├── models/                    # Trained model files
├── results/                   # Analysis results and visualizations
├── docs/                      # Documentation
├── tests/                     # Unit tests
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore file
└── README.md                 # This file
```

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Predictive_Maintainance_Project.git
   cd Predictive_Maintainance_Project
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 📈 Methodology

### 1. Data Preprocessing
- Data cleaning and validation
- Feature extraction from GPS and sensor data
- Time series data preparation
- Weather data integration

### 2. Feature Engineering
- Battery degradation indicators
- Usage pattern metrics
- Environmental impact features
- Route complexity measures

### 3. Model Development
- **Regression Models**: For continuous predictions (battery life, energy consumption)
- **Classification Models**: For maintenance alerts and failure prediction
- **Time Series Models**: For trend analysis and forecasting
- **Deep Learning**: LSTM/GRU for sequential pattern recognition

### 4. Evaluation Metrics
- Mean Absolute Error (MAE)
- Root Mean Square Error (RMSE)
- R² Score
- Precision, Recall, F1-Score
- Time-to-failure accuracy

## 🎯 Use Cases

1. **Fleet Management**: Optimize maintenance schedules for e-mobility fleets
2. **User Recommendations**: Provide riders with battery health insights
3. **Route Optimization**: Suggest energy-efficient routes
4. **Warranty Analysis**: Predict component lifespan for warranty planning
5. **Urban Planning**: Inform infrastructure decisions for e-mobility

## 🔬 Research Applications

- Energy consumption modeling for electric vehicles
- Battery health monitoring and prediction
- Urban mobility pattern analysis
- Sustainable transportation research
- IoT sensor data analysis

## 📊 Expected Outcomes

- Accurate battery life prediction models
- Optimized maintenance scheduling algorithms
- Energy consumption forecasting tools
- Performance benchmarking metrics
- Insights for sustainable urban mobility

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Data Source**: SFIEssential/DualEMobilityData-datasets
- **Institution**: Dublin City University
- **Funding**: Science Foundation Ireland (21/FFP-P/10266, 12/RC/2289_P2)
- **Ethics Approval**: DCUREC/2023/025

## 📞 Contact

**Project Maintainer**: [Your Name]
- Email: [your.email@example.com]
- LinkedIn: [Your LinkedIn Profile]
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)

## 🏷️ Tags

`machine-learning` `predictive-maintenance` `e-mobility` `electric-vehicles` `battery-health` `energy-consumption` `iot` `time-series` `python` `data-science`

---

*Last Updated: August 21, 2025*
