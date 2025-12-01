"""
Data loading utilities for APD crime data.
"""
import pandas as pd
import geopandas as gpd
from pathlib import Path
from typing import List, Optional, Dict
from shapely.geometry import Point

from src.config.settings import DATA_FILES, CAMPUSES
from src.utils.logger import setup_logger

logger = setup_logger("data_loader")


class APDDataLoader:
    """Loader for Atlanta Police Department crime data."""
    
    def __init__(self):
        """Initialize the data loader."""
        self.data_files = DATA_FILES
        
    def load_2009_2020_data(self) -> pd.DataFrame:
        """
        Load 2009-2020 APD data (3 categories).
        
        Returns:
            DataFrame with standardized columns
        """
        logger.info("Loading 2009-2020 APD data...")
        file_path = self.data_files["apd_2009_2020"]
        
        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found: {file_path}")
        
        df = pd.read_csv(file_path)
        logger.info(f"Loaded {len(df)} records from 2009-2020 dataset")
        
        # Standardize column names
        df = df.rename(columns={
            "Report Number": "report_number",
            "Report Date": "report_date",
            "Day Occurred": "day_occurred",
            "Occur Time": "occur_time",
            "Zone": "zone",
            "Location": "location",
            "Crime Type": "crime_type",
            "ObjectId": "object_id",
            "x": "x_projected",
            "y": "y_projected",
        })
        
        # Add source column
        df["data_source"] = "apd_2009_2020"
        
        return df
    
    def load_2021_2025_burglary(self) -> pd.DataFrame:
        """
        Load 2021-2025 burglary data.
        
        Returns:
            DataFrame with standardized columns
        """
        logger.info("Loading 2021-2025 burglary data...")
        file_path = self.data_files["apd_2021_2025_burglary"]
        
        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found: {file_path}")
        
        df = pd.read_csv(file_path)
        logger.info(f"Loaded {len(df)} records from 2021-2025 burglary dataset")
        
        # Standardize column names
        df = df.rename(columns={
            "OBJECTID": "object_id",
            "IncidentNumber": "report_number",
            "ReportDate": "report_date",
            "OccurredFromDate": "occurred_from_date",
            "OccurredToDate": "occurred_to_date",
            "Day_of_the_week": "day_occurred",
            "Day_Number": "day_number",
            "NIBRS_Offense": "crime_type",
            "StreetAddress": "location",
            "LocationType": "location_type",
            "Longitude": "longitude",
            "Latitude": "latitude",
            "Zone_int": "zone",
            "BEAT_Text": "beat",
            "DISTRICT": "district",
            "NPU": "npu",
            "NhoodName": "neighborhood",
            "x": "x_projected",
            "y": "y_projected",
        })
        
        # Add source column
        df["data_source"] = "apd_2021_2025_burglary"
        
        return df
    
    def load_2021_2025_larceny(self) -> pd.DataFrame:
        """
        Load 2021-2025 larceny data.
        
        Returns:
            DataFrame with standardized columns
        """
        logger.info("Loading 2021-2025 larceny data...")
        file_path = self.data_files["apd_2021_2025_larceny"]
        
        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found: {file_path}")
        
        df = pd.read_csv(file_path)
        logger.info(f"Loaded {len(df)} records from 2021-2025 larceny dataset")
        
        # Standardize column names (same as burglary)
        df = df.rename(columns={
            "OBJECTID": "object_id",
            "IncidentNumber": "report_number",
            "ReportDate": "report_date",
            "OccurredFromDate": "occurred_from_date",
            "OccurredToDate": "occurred_to_date",
            "Day_of_the_week": "day_occurred",
            "Day_Number": "day_number",
            "NIBRS_Offense": "crime_type",
            "StreetAddress": "location",
            "LocationType": "location_type",
            "Longitude": "longitude",
            "Latitude": "latitude",
            "Zone_int": "zone",
            "BEAT_Text": "beat",
            "DISTRICT": "district",
            "NPU": "npu",
            "NhoodName": "neighborhood",
            "x": "x_projected",
            "y": "y_projected",
        })
        
        # Add source column
        df["data_source"] = "apd_2021_2025_larceny"
        
        return df
    
    def load_all_data(self) -> pd.DataFrame:
        """
        Load all APD data and combine into a single DataFrame.
        
        Returns:
            Combined DataFrame with all crime data
        """
        logger.info("Loading all APD data sources...")
        
        # Load individual datasets
        df_2009_2020 = self.load_2009_2020_data()
        df_burglary = self.load_2021_2025_burglary()
        df_larceny = self.load_2021_2025_larceny()
        
        # Combine datasets
        # Need to handle different column structures
        all_dfs = []
        
        # Process 2009-2020 data
        df_old = df_2009_2020.copy()
        all_dfs.append(df_old)
        
        # Process 2021-2025 data
        df_new = pd.concat([df_burglary, df_larceny], ignore_index=True)
        all_dfs.append(df_new)
        
        # Combine all
        combined_df = pd.concat(all_dfs, ignore_index=True, sort=False)
        
        logger.info(f"Combined dataset contains {len(combined_df)} total records")
        
        return combined_df
    
    def convert_to_geodataframe(
        self, 
        df: pd.DataFrame,
        use_projected: bool = False
    ) -> gpd.GeoDataFrame:
        """
        Convert DataFrame to GeoDataFrame with geometry.
        
        Args:
            df: Input DataFrame
            use_projected: Whether to use projected coordinates (x, y) or lat/lon
            
        Returns:
            GeoDataFrame with point geometries
        """
        logger.info("Converting to GeoDataFrame...")
        
        df = df.copy()
        
        if use_projected and "x_projected" in df.columns and "y_projected" in df.columns:
            # Use projected coordinates (Web Mercator EPSG:3857)
            # Filter out invalid coordinates
            df = df.dropna(subset=["x_projected", "y_projected"])
            df = df[(df["x_projected"] != 0) | (df["y_projected"] != 0)]
            
            geometry = [Point(xy) for xy in zip(df["x_projected"], df["y_projected"])]
            gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:3857")
            
        else:
            # Use lat/lon coordinates
            # First, try to get lat/lon from existing columns
            if "latitude" in df.columns and "longitude" in df.columns:
                df = df.dropna(subset=["latitude", "longitude"])
                df = df[(df["latitude"] != 0) & (df["longitude"] != 0)]
                geometry = [Point(xy) for xy in zip(df["longitude"], df["latitude"])]
                
            # If lat/lon not available, convert from projected coordinates
            elif "x_projected" in df.columns and "y_projected" in df.columns:
                df = df.dropna(subset=["x_projected", "y_projected"])
                df = df[(df["x_projected"] != 0) | (df["y_projected"] != 0)]
                
                # Create temporary GeoDataFrame with projected CRS
                geometry = [Point(xy) for xy in zip(df["x_projected"], df["y_projected"])]
                gdf_temp = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:3857")
                
                # Convert to WGS84
                gdf_temp = gdf_temp.to_crs("EPSG:4326")
                
                # Extract lat/lon
                df["longitude"] = gdf_temp.geometry.x
                df["latitude"] = gdf_temp.geometry.y
                geometry = gdf_temp.geometry
                
                gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")
                logger.info(f"Created GeoDataFrame with {len(gdf)} valid geometries")
                return gdf
            else:
                raise ValueError("No valid coordinate columns found")
            
            gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")
        
        logger.info(f"Created GeoDataFrame with {len(gdf)} valid geometries")
        return gdf

