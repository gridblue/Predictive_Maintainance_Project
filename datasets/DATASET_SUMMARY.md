# DualEMobilityData Datasets Summary

## Overview
Successfully downloaded comprehensive e-mobility datasets from: https://github.com/SFIEssential/DualEMobilityData-datasets

This repository contains open-source datasets for advancing research in e-mobility energy consumption modeling, collected in real-world conditions around Dublin City University.

## Dataset Structure

### Location
```
c:\Users\tejus\OneDrive\Documents\Visual_code_python\Predictive_Maintainance_Project\datasets\DualEMobilityData-datasets\
```

### Contents

#### 1. E-Bike Dataset (36 trips)
- **Equipment**: Electric Trekking Bike T1 (Eleglide E-bike)
- **Motor**: 250W with top speed of 25 km/h
- **Battery**: 450 Wh with 100 km range
- **Features**: 5 levels of power assist

**Files:**
- `datasets/e-bike/data/data_with_real_timestamp/` - 36 trip files (trip_1.csv to trip_36.csv)
- `datasets/e-bike/data/data_with_relative_timestamp/` - Same trips with relative timestamps
- `datasets/e-bike/Index Table.csv` - Summary of all trips with collector info
- `datasets/e-bike/fake_bike_data.csv` - Synthetic data generated using SDV
- `datasets/e-bike/sdv_bike_data_generator.ipynb` - Jupyter notebook for synthetic data generation

#### 2. E-Scooter Dataset (30 trips)
- **Equipment**: Mi Electric Scooter Pro 2 (Xiaomi)
- **Motor**: 600W 
- **Battery**: 446 Wh high-capacity lithium battery
- **Speed modes**: 3 modes (data collected in sports mode: 0-25 km/h)

**Files:**
- `datasets/e-scooter/data/data_with_real_timestamp/` - 30 trip files (trip_1.csv to trip_30.csv)
- `datasets/e-scooter/data/data_with_relative_timestamp/` - Same trips with relative timestamps
- `datasets/e-scooter/data_summary.csv` - Summary of each trip with characteristics
- `datasets/e-scooter/scooter_fake_data_new.csv` - Synthetic data generated using SDV
- `datasets/e-scooter/sdv_scooter_data_generator.ipynb` - Jupyter notebook for synthetic data generation

#### 3. Additional Resources
- `img/` - Visualization images and diagrams
- `README.md` - Detailed documentation
- `LICENSE` - MIT License

## Data Attributes

### E-Bike Data Includes:
- Timestamps and GPS coordinates
- Altitude and speed measurements
- Assistance level (5 levels)
- Distance traveled
- Battery State of Charge (SOC)
- Energy consumption and efficiency
- Weather data integration
- Collector height/weight information

### E-Scooter Data Includes:
- Timestamps and GPS coordinates
- Altitude and speed measurements
- Battery State of Charge (SOC)
- Distance traveled
- Weather conditions
- Energy consumption metrics

## Data Collection Methods

### E-Bike:
- iGS630 GPS Bike Computer (iGPSPORT)
- LivLov V2 Bike Cadence and Speed Sensors
- Custom nonlinear equation for SOC calculation

### E-Scooter:
- Mi Home mobile application (Android - Samsung Galaxy A53)
- GPS-Tracker Pro mobile app (iPhone 11)
- pytesseract for SOC extraction from screen recordings

## Synthetic Data
Both datasets include synthetic data generated using Python's Synthetic Data Vault (SDV) library:
- **E-Bike**: Contains 10,000 synthetic records
- **E-Scooter**: Contains additional synthetic records
- Quality scores: ~80% overall quality

## Use Cases
Perfect for:
- Predictive maintenance modeling
- Energy consumption analysis
- Route optimization
- Battery life prediction
- Machine learning model training
- Research in e-mobility efficiency

## License
MIT License - Open for academic and research purposes

## Ethics & Compliance
Research approved by Dublin City University Data Protection Office and Research Ethics Committee (Reference: DCUREC/2023/025)

---
*Downloaded on: August 21, 2025*
*Total Files: 66 trip CSV files + summary files + synthetic datasets + documentation*
