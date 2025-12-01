"""
Data cleaning and standardization utilities.
"""
import pandas as pd
import numpy as np
from datetime import datetime
from typing import List, Optional, Dict

from src.config.settings import CRIME_TYPE_MAPPING
from src.utils.logger import setup_logger

logger = setup_logger("data_cleaner")


class DataCleaner:
    """Clean and standardize APD crime data."""
    
    def __init__(self):
        """Initialize the data cleaner."""
        self.crime_type_mapping = CRIME_TYPE_MAPPING
        
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply all cleaning steps to the data.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Cleaned DataFrame
        """
        logger.info("Starting data cleaning process...")
        
        df = df.copy()
        initial_count = len(df)
        
        # 1. Standardize crime types
        df = self._standardize_crime_types(df)
        
        # 2. Parse and standardize dates
        df = self._standardize_dates(df)
        
        # 3. Handle missing values
        df = self._handle_missing_values(df)
        
        # 4. Remove duplicates
        df = self._remove_duplicates(df)
        
        # 5. Validate coordinates
        df = self._validate_coordinates(df)
        
        # 6. Add derived temporal features
        df = self._add_temporal_features(df)
        
        final_count = len(df)
        removed_count = initial_count - final_count
        removed_pct = (removed_count / initial_count) * 100 if initial_count > 0 else 0
        
        logger.info(f"Data cleaning complete. Removed {removed_count} records ({removed_pct:.2f}%)")
        logger.info(f"Final dataset: {final_count} records")
        
        return df
    
    def _standardize_crime_types(self, df: pd.DataFrame) -> pd.DataFrame:
        """Standardize crime type categories."""
        logger.info("Standardizing crime types...")
        
        df = df.copy()
        
        def categorize_crime(crime_str):
            if pd.isna(crime_str):
                return "unknown"
            
            crime_upper = str(crime_str).upper()
            
            # Check for burglary
            for burglary_type in self.crime_type_mapping["burglary"]:
                if burglary_type.upper() in crime_upper:
                    return "burglary"
            
            # Check for larceny
            for larceny_type in self.crime_type_mapping["larceny"]:
                if larceny_type.upper() in crime_upper or "LARCENY" in crime_upper:
                    return "larceny"
            
            return "other"
        
        df["crime_category"] = df["crime_type"].apply(categorize_crime)
        
        # Log distribution
        category_counts = df["crime_category"].value_counts()
        logger.info(f"Crime category distribution:\n{category_counts}")
        
        return df
    
    def _standardize_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Parse and standardize date columns."""
        logger.info("Standardizing dates...")
        
        df = df.copy()
        
        # Parse report_date
        if "report_date" in df.columns:
            df["report_date"] = pd.to_datetime(df["report_date"], errors="coerce")
        
        # For 2021-2025 data, use occurred_from_date as primary date
        if "occurred_from_date" in df.columns:
            df["occurred_date"] = pd.to_datetime(df["occurred_from_date"], errors="coerce")
        else:
            df["occurred_date"] = df["report_date"]
        
        # Drop records with invalid dates
        before_count = len(df)
        df = df.dropna(subset=["occurred_date"])
        after_count = len(df)
        
        if before_count != after_count:
            logger.warning(f"Dropped {before_count - after_count} records with invalid dates")
        
        return df
    
    def _handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values in critical columns."""
        logger.info("Handling missing values...")
        
        df = df.copy()
        
        # Check for missing critical columns
        critical_cols = ["occurred_date", "crime_category"]
        
        # Report missing values
        missing_report = df[critical_cols].isnull().sum()
        if missing_report.sum() > 0:
            logger.warning(f"Missing values in critical columns:\n{missing_report}")
        
        # Drop rows with missing critical values
        before_count = len(df)
        df = df.dropna(subset=critical_cols)
        after_count = len(df)
        
        if before_count != after_count:
            logger.info(f"Dropped {before_count - after_count} records with missing critical values")
        
        return df
    
    def _remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate records."""
        logger.info("Removing duplicates...")
        
        df = df.copy()
        
        # Define duplicate check columns
        duplicate_cols = ["report_number", "occurred_date"]
        duplicate_cols = [col for col in duplicate_cols if col in df.columns]
        
        if not duplicate_cols:
            logger.warning("No duplicate check columns available")
            return df
        
        before_count = len(df)
        df = df.drop_duplicates(subset=duplicate_cols, keep="first")
        after_count = len(df)
        
        duplicates_removed = before_count - after_count
        if duplicates_removed > 0:
            logger.info(f"Removed {duplicates_removed} duplicate records")
        
        return df
    
    def _validate_coordinates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Validate coordinate values."""
        logger.info("Validating coordinates...")
        
        df = df.copy()
        before_count = len(df)
        
        # Check latitude/longitude if available
        if "latitude" in df.columns and "longitude" in df.columns:
            # Remove invalid coordinates
            df = df[
                (df["latitude"].notna()) & 
                (df["longitude"].notna()) &
                (df["latitude"] != 0) & 
                (df["longitude"] != 0) &
                (df["latitude"].between(33.6, 33.9)) &  # Atlanta latitude range
                (df["longitude"].between(-84.6, -84.2))  # Atlanta longitude range
            ]
        
        # Check projected coordinates if available
        elif "x_projected" in df.columns and "y_projected" in df.columns:
            df = df[
                (df["x_projected"].notna()) & 
                (df["y_projected"].notna()) &
                (df["x_projected"] != 0) & 
                (df["y_projected"] != 0)
            ]
        
        after_count = len(df)
        invalid_count = before_count - after_count
        
        if invalid_count > 0:
            logger.info(f"Removed {invalid_count} records with invalid coordinates")
        
        return df
    
    def _add_temporal_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add derived temporal features."""
        logger.info("Adding temporal features...")
        
        df = df.copy()
        
        # Extract date components
        df["year"] = df["occurred_date"].dt.year
        df["month"] = df["occurred_date"].dt.month
        df["day"] = df["occurred_date"].dt.day
        df["day_of_week"] = df["occurred_date"].dt.dayofweek  # 0=Monday, 6=Sunday
        df["week_of_year"] = df["occurred_date"].dt.isocalendar().week
        df["quarter"] = df["occurred_date"].dt.quarter
        
        # Add year-week identifier for aggregation
        df["year_week"] = df["occurred_date"].dt.strftime("%Y-W%W")
        
        # Add is_weekend flag
        df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
        
        logger.info("Temporal features added successfully")
        
        return df
    
    def filter_by_crime_type(
        self, 
        df: pd.DataFrame, 
        crime_types: List[str]
    ) -> pd.DataFrame:
        """
        Filter dataset by crime type.
        
        Args:
            df: Input DataFrame
            crime_types: List of crime categories to keep (e.g., ['burglary', 'larceny'])
            
        Returns:
            Filtered DataFrame
        """
        logger.info(f"Filtering for crime types: {crime_types}")
        
        before_count = len(df)
        df_filtered = df[df["crime_category"].isin(crime_types)].copy()
        after_count = len(df_filtered)
        
        logger.info(f"Filtered from {before_count} to {after_count} records")
        
        return df_filtered
    
    def filter_by_date_range(
        self,
        df: pd.DataFrame,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> pd.DataFrame:
        """
        Filter dataset by date range.
        
        Args:
            df: Input DataFrame
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            
        Returns:
            Filtered DataFrame
        """
        logger.info(f"Filtering by date range: {start_date} to {end_date}")
        
        df_filtered = df.copy()
        before_count = len(df_filtered)
        
        if start_date:
            df_filtered = df_filtered[df_filtered["occurred_date"] >= pd.to_datetime(start_date)]
        
        if end_date:
            df_filtered = df_filtered[df_filtered["occurred_date"] <= pd.to_datetime(end_date)]
        
        after_count = len(df_filtered)
        logger.info(f"Filtered from {before_count} to {after_count} records")
        
        return df_filtered

