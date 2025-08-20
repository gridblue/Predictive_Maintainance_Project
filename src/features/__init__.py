"""
Feature engineering utilities for predictive maintenance.
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Optional
from scipy import stats
from sklearn.preprocessing import StandardScaler, MinMaxScaler


class BatteryFeatureExtractor:
    """
    Extract battery-related features for predictive maintenance.
    """
    
    @staticmethod
    def calculate_soc_features(df: pd.DataFrame, soc_col: str = 'SOC') -> pd.DataFrame:
        """
        Calculate State of Charge (SOC) related features.
        
        Args:
            df: Input DataFrame with SOC data
            soc_col: Name of the SOC column
            
        Returns:
            DataFrame with SOC features
        """
        features = df.copy()
        
        # SOC trend features
        features['soc_rate'] = features[soc_col].diff()
        features['soc_acceleration'] = features['soc_rate'].diff()
        features['soc_volatility'] = features['soc_rate'].rolling(window=10).std()
        
        # Cumulative SOC drop
        features['cumulative_soc_drop'] = (features[soc_col].iloc[0] - features[soc_col]).cumsum()
        
        # SOC efficiency (distance per SOC unit)
        if 'distance' in features.columns:
            features['soc_efficiency'] = features['distance'] / features['soc_rate'].abs()
            features['soc_efficiency'] = features['soc_efficiency'].replace([np.inf, -np.inf], np.nan)
        
        return features
    
    @staticmethod
    def detect_charging_cycles(df: pd.DataFrame, soc_col: str = 'SOC') -> pd.DataFrame:
        """
        Detect charging and discharging cycles.
        
        Args:
            df: Input DataFrame
            soc_col: Name of the SOC column
            
        Returns:
            DataFrame with cycle information
        """
        features = df.copy()
        
        # Detect if charging (SOC increasing) or discharging
        features['is_charging'] = features[soc_col].diff() > 0
        features['is_discharging'] = features[soc_col].diff() < 0
        
        # Count cycle changes
        features['charge_cycle_change'] = features['is_charging'].astype(int).diff().abs()
        features['cycle_count'] = features['charge_cycle_change'].cumsum()
        
        return features


class UsageFeatureExtractor:
    """
    Extract usage pattern features.
    """
    
    @staticmethod
    def calculate_speed_features(df: pd.DataFrame, speed_col: str = 'speed') -> pd.DataFrame:
        """
        Calculate speed-related features.
        
        Args:
            df: Input DataFrame
            speed_col: Name of the speed column
            
        Returns:
            DataFrame with speed features
        """
        features = df.copy()
        
        # Basic speed statistics
        features['speed_mean'] = features[speed_col].rolling(window=10).mean()
        features['speed_std'] = features[speed_col].rolling(window=10).std()
        features['speed_max'] = features[speed_col].rolling(window=10).max()
        features['speed_min'] = features[speed_col].rolling(window=10).min()
        
        # Speed change features
        features['acceleration'] = features[speed_col].diff()
        features['jerk'] = features['acceleration'].diff()
        
        # Aggressive driving indicators
        features['hard_acceleration'] = (features['acceleration'] > features['acceleration'].quantile(0.9)).astype(int)
        features['hard_braking'] = (features['acceleration'] < features['acceleration'].quantile(0.1)).astype(int)
        
        return features
    
    @staticmethod
    def calculate_route_complexity(df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate route complexity features.
        
        Args:
            df: Input DataFrame with GPS coordinates
            
        Returns:
            DataFrame with route complexity features
        """
        features = df.copy()
        
        # Calculate distance between consecutive points
        if all(col in features.columns for col in ['latitude', 'longitude']):
            features['distance_delta'] = np.sqrt(
                (features['latitude'].diff() ** 2) + (features['longitude'].diff() ** 2)
            )
            
            # Route tortuosity (how winding the route is)
            features['cumulative_distance'] = features['distance_delta'].cumsum()
            straight_line_distance = np.sqrt(
                (features['latitude'].iloc[-1] - features['latitude'].iloc[0]) ** 2 +
                (features['longitude'].iloc[-1] - features['longitude'].iloc[0]) ** 2
            )
            features['tortuosity'] = features['cumulative_distance'] / straight_line_distance
        
        # Altitude-based features
        if 'altitude' in features.columns:
            features['elevation_change'] = features['altitude'].diff()
            features['elevation_gain'] = features['elevation_change'].where(features['elevation_change'] > 0, 0).cumsum()
            features['elevation_loss'] = features['elevation_change'].where(features['elevation_change'] < 0, 0).abs().cumsum()
            features['grade'] = features['elevation_change'] / features.get('distance_delta', 1)
        
        return features


class EnvironmentalFeatureExtractor:
    """
    Extract environmental features that affect vehicle performance.
    """
    
    @staticmethod
    def encode_weather_features(df: pd.DataFrame, weather_col: str = 'weather') -> pd.DataFrame:
        """
        Encode weather features.
        
        Args:
            df: Input DataFrame
            weather_col: Name of the weather column
            
        Returns:
            DataFrame with encoded weather features
        """
        features = df.copy()
        
        # One-hot encode weather conditions
        weather_dummies = pd.get_dummies(features[weather_col], prefix='weather')
        features = pd.concat([features, weather_dummies], axis=1)
        
        # Weather severity score (example mapping)
        weather_severity = {
            'Clear': 1,
            'Partly cloudy': 2,
            'Cloudy': 3,
            'Overcast': 4,
            'Light rain': 5,
            'Rain': 6,
            'Heavy rain': 7
        }
        features['weather_severity'] = features[weather_col].map(weather_severity).fillna(3)
        
        return features
    
    @staticmethod
    def calculate_temporal_features(df: pd.DataFrame, timestamp_col: str) -> pd.DataFrame:
        """
        Calculate temporal features that might affect maintenance needs.
        
        Args:
            df: Input DataFrame
            timestamp_col: Name of the timestamp column
            
        Returns:
            DataFrame with temporal features
        """
        features = df.copy()
        features[timestamp_col] = pd.to_datetime(features[timestamp_col])
        
        # Time-based features
        features['hour'] = features[timestamp_col].dt.hour
        features['day_of_week'] = features[timestamp_col].dt.dayofweek
        features['month'] = features[timestamp_col].dt.month
        features['quarter'] = features[timestamp_col].dt.quarter
        
        # Derived temporal features
        features['is_weekend'] = features['day_of_week'].isin([5, 6]).astype(int)
        features['is_rush_hour'] = features['hour'].isin([7, 8, 9, 17, 18, 19]).astype(int)
        features['is_peak_season'] = features['month'].isin([6, 7, 8]).astype(int)  # Summer months
        
        # Cyclical encoding for temporal features
        features['hour_sin'] = np.sin(2 * np.pi * features['hour'] / 24)
        features['hour_cos'] = np.cos(2 * np.pi * features['hour'] / 24)
        features['day_sin'] = np.sin(2 * np.pi * features['day_of_week'] / 7)
        features['day_cos'] = np.cos(2 * np.pi * features['day_of_week'] / 7)
        
        return features


class MaintenanceFeatureExtractor:
    """
    Extract features specifically for predictive maintenance.
    """
    
    @staticmethod
    def calculate_wear_indicators(df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate wear and tear indicators.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with wear indicators
        """
        features = df.copy()
        
        # Cumulative usage metrics
        if 'distance' in features.columns:
            features['cumulative_distance'] = features['distance'].cumsum()
            features['distance_rate'] = features['distance'].rolling(window=10).mean()
        
        # Operating time
        features['operating_time'] = range(len(features))
        
        # Stress indicators
        if 'speed' in features.columns and 'acceleration' in features.columns:
            features['speed_variance'] = features['speed'].rolling(window=10).var()
            features['acceleration_variance'] = features['acceleration'].rolling(window=10).var()
            
            # High stress conditions
            features['high_speed_time'] = (features['speed'] > features['speed'].quantile(0.8)).astype(int)
            features['high_acceleration_time'] = (features['acceleration'].abs() > features['acceleration'].abs().quantile(0.8)).astype(int)
        
        return features
    
    @staticmethod
    def create_target_variables(df: pd.DataFrame, soc_col: str = 'SOC') -> pd.DataFrame:
        """
        Create target variables for maintenance prediction.
        
        Args:
            df: Input DataFrame
            soc_col: Name of the SOC column
            
        Returns:
            DataFrame with target variables
        """
        features = df.copy()
        
        # Battery degradation indicators
        features['soc_efficiency_drop'] = features[soc_col].iloc[0] - features[soc_col]
        features['performance_degradation'] = features['soc_efficiency_drop'] / features.get('cumulative_distance', 1)
        
        # Maintenance urgency score (0-1)
        # This is a simplified example - in practice, this would be based on actual maintenance records
        features['maintenance_urgency'] = np.clip(
            features['performance_degradation'] / features['performance_degradation'].max(), 0, 1
        )
        
        # Binary maintenance flag (threshold-based)
        features['needs_maintenance'] = (features['maintenance_urgency'] > 0.7).astype(int)
        
        return features
