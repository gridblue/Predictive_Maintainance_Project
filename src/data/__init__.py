"""
Data loading and preprocessing utilities for e-mobility datasets.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import logging

logger = logging.getLogger(__name__)


class EMobilityDataLoader:
    """
    Data loader for e-mobility datasets (e-bike and e-scooter).
    """
    
    def __init__(self, data_path: str):
        """
        Initialize the data loader.
        
        Args:
            data_path: Path to the datasets directory
        """
        self.data_path = Path(data_path)
        self.ebike_path = self.data_path / "DualEMobilityData-datasets" / "datasets" / "e-bike"
        self.escooter_path = self.data_path / "DualEMobilityData-datasets" / "datasets" / "e-scooter"
    
    def load_ebike_trips(self, timestamp_type: str = "real") -> List[pd.DataFrame]:
        """
        Load all e-bike trip data.
        
        Args:
            timestamp_type: Type of timestamp data ("real" or "relative")
            
        Returns:
            List of DataFrames, one for each trip
        """
        data_dir = self.ebike_path / "data" / f"data_with_{timestamp_type}_timestamp"
        trip_files = sorted(data_dir.glob("trip_*.csv"))
        
        trips = []
        for file in trip_files:
            try:
                df = pd.read_csv(file)
                df['trip_id'] = file.stem
                trips.append(df)
                logger.info(f"Loaded {file.name} with {len(df)} records")
            except Exception as e:
                logger.error(f"Error loading {file.name}: {e}")
        
        return trips
    
    def load_escooter_trips(self, timestamp_type: str = "real") -> List[pd.DataFrame]:
        """
        Load all e-scooter trip data.
        
        Args:
            timestamp_type: Type of timestamp data ("real" or "relative")
            
        Returns:
            List of DataFrames, one for each trip
        """
        data_dir = self.escooter_path / "data" / f"data_with_{timestamp_type}_timestamp"
        trip_files = sorted(data_dir.glob("trip_*.csv"))
        
        trips = []
        for file in trip_files:
            try:
                df = pd.read_csv(file)
                df['trip_id'] = file.stem
                trips.append(df)
                logger.info(f"Loaded {file.name} with {len(df)} records")
            except Exception as e:
                logger.error(f"Error loading {file.name}: {e}")
        
        return trips
    
    def load_ebike_summary(self) -> pd.DataFrame:
        """Load e-bike summary data."""
        summary_file = self.ebike_path / "Index Table.csv"
        return pd.read_csv(summary_file)
    
    def load_escooter_summary(self) -> pd.DataFrame:
        """Load e-scooter summary data."""
        summary_file = self.escooter_path / "data_summary.csv"
        return pd.read_csv(summary_file)
    
    def combine_trips(self, trips: List[pd.DataFrame]) -> pd.DataFrame:
        """
        Combine multiple trip DataFrames into a single DataFrame.
        
        Args:
            trips: List of trip DataFrames
            
        Returns:
            Combined DataFrame
        """
        return pd.concat(trips, ignore_index=True)


class DataPreprocessor:
    """
    Data preprocessing utilities for e-mobility data.
    """
    
    @staticmethod
    def clean_data(df: pd.DataFrame) -> pd.DataFrame:
        """
        Basic data cleaning operations.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Cleaned DataFrame
        """
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.dropna()
        
        # Reset index
        df = df.reset_index(drop=True)
        
        return df
    
    @staticmethod
    def extract_datetime_features(df: pd.DataFrame, timestamp_col: str) -> pd.DataFrame:
        """
        Extract datetime features from timestamp column.
        
        Args:
            df: Input DataFrame
            timestamp_col: Name of the timestamp column
            
        Returns:
            DataFrame with additional datetime features
        """
        df = df.copy()
        df[timestamp_col] = pd.to_datetime(df[timestamp_col])
        
        df['hour'] = df[timestamp_col].dt.hour
        df['day_of_week'] = df[timestamp_col].dt.dayofweek
        df['month'] = df[timestamp_col].dt.month
        df['is_weekend'] = df['day_of_week'].isin([5, 6])
        
        return df
    
    @staticmethod
    def calculate_trip_metrics(df: pd.DataFrame) -> Dict[str, float]:
        """
        Calculate basic trip metrics.
        
        Args:
            df: Trip DataFrame
            
        Returns:
            Dictionary of trip metrics
        """
        metrics = {}
        
        if 'distance' in df.columns:
            metrics['total_distance'] = df['distance'].sum()
            metrics['avg_speed'] = df['distance'].sum() / (len(df) / 3600)  # Assuming 1 second intervals
        
        if 'SOC' in df.columns:
            metrics['soc_start'] = df['SOC'].iloc[0]
            metrics['soc_end'] = df['SOC'].iloc[-1]
            metrics['soc_drop'] = metrics['soc_start'] - metrics['soc_end']
        
        if 'altitude' in df.columns:
            metrics['elevation_gain'] = df[df['altitude'].diff() > 0]['altitude'].diff().sum()
            metrics['elevation_loss'] = abs(df[df['altitude'].diff() < 0]['altitude'].diff().sum())
        
        return metrics
