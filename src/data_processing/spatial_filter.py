"""
Spatial filtering utilities for campus proximity analysis.
"""
import geopandas as gpd
import pandas as pd
from shapely.geometry import Point
from typing import Dict, List, Optional

from src.config.settings import CAMPUSES, CAMPUS_RADIUS_METERS
from src.utils.logger import setup_logger

logger = setup_logger("spatial_filter")


class SpatialFilter:
    """Filter crime data by proximity to campuses."""
    
    def __init__(self, radius_meters: float = CAMPUS_RADIUS_METERS):
        """
        Initialize spatial filter.
        
        Args:
            radius_meters: Buffer radius around each campus in meters
        """
        self.radius_meters = radius_meters
        self.campuses = CAMPUSES
        self.campus_buffers = self._create_campus_buffers()
        
    def _create_campus_buffers(self) -> gpd.GeoDataFrame:
        """
        Create buffer zones around each campus.
        
        Returns:
            GeoDataFrame with campus buffer geometries
        """
        logger.info(f"Creating campus buffers with {self.radius_meters}m radius...")
        
        campus_data = []
        
        for campus_code, campus_info in self.campuses.items():
            # Create point geometry
            point = Point(campus_info["longitude"], campus_info["latitude"])
            
            campus_data.append({
                "campus_code": campus_code,
                "campus_name": campus_info["name"],
                "latitude": campus_info["latitude"],
                "longitude": campus_info["longitude"],
                "geometry": point,
            })
        
        # Create GeoDataFrame with WGS84 CRS
        gdf = gpd.GeoDataFrame(campus_data, crs="EPSG:4326")
        
        # Convert to projected CRS for accurate buffering (UTM Zone 16N for Atlanta)
        gdf_projected = gdf.to_crs("EPSG:32616")
        
        # Create buffers
        gdf_projected["geometry"] = gdf_projected.geometry.buffer(self.radius_meters)
        
        # Convert back to WGS84
        gdf_buffers = gdf_projected.to_crs("EPSG:4326")
        
        logger.info(f"Created {len(gdf_buffers)} campus buffer zones")
        
        return gdf_buffers
    
    def filter_by_campus_proximity(
        self,
        gdf: gpd.GeoDataFrame,
        campus_code: Optional[str] = None,
    ) -> gpd.GeoDataFrame:
        """
        Filter crime incidents by proximity to campus(es).
        
        Args:
            gdf: GeoDataFrame with crime incidents
            campus_code: Optional specific campus code (e.g., 'GSU', 'GT')
                        If None, includes all campuses
        
        Returns:
            Filtered GeoDataFrame with campus proximity information
        """
        logger.info("Filtering by campus proximity...")
        
        # Ensure CRS match
        if gdf.crs != self.campus_buffers.crs:
            gdf = gdf.to_crs(self.campus_buffers.crs)
        
        # Filter by specific campus if provided
        if campus_code:
            if campus_code not in self.campuses:
                raise ValueError(f"Invalid campus code: {campus_code}")
            buffers = self.campus_buffers[self.campus_buffers["campus_code"] == campus_code]
        else:
            buffers = self.campus_buffers
        
        # Spatial join to find incidents within buffers
        gdf_filtered = gpd.sjoin(
            gdf,
            buffers[["campus_code", "campus_name", "geometry"]],
            how="inner",
            predicate="within",
        )
        
        # Remove duplicate columns from join
        if "index_right" in gdf_filtered.columns:
            gdf_filtered = gdf_filtered.drop(columns=["index_right"])
        
        logger.info(f"Found {len(gdf_filtered)} incidents near campus(es)")
        
        return gdf_filtered
    
    def assign_nearest_campus(self, gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
        """
        Assign each incident to the nearest campus.
        
        Args:
            gdf: GeoDataFrame with crime incidents
            
        Returns:
            GeoDataFrame with nearest campus information
        """
        logger.info("Assigning nearest campus to each incident...")
        
        # Ensure CRS match
        if gdf.crs != self.campus_buffers.crs:
            gdf = gdf.to_crs(self.campus_buffers.crs)
        
        # Convert to projected CRS for distance calculation
        gdf_proj = gdf.to_crs("EPSG:32616")
        campus_points = self.campus_buffers.to_crs("EPSG:32616")
        
        # Calculate distance to each campus
        for _, campus in campus_points.iterrows():
            campus_code = campus["campus_code"]
            campus_centroid = Point(campus["longitude"], campus["latitude"])
            campus_centroid = gpd.GeoSeries([campus_centroid], crs="EPSG:4326").to_crs("EPSG:32616")[0]
            
            gdf_proj[f"dist_to_{campus_code}"] = gdf_proj.geometry.distance(campus_centroid)
        
        # Find nearest campus
        distance_cols = [col for col in gdf_proj.columns if col.startswith("dist_to_")]
        gdf_proj["nearest_campus"] = gdf_proj[distance_cols].idxmin(axis=1).str.replace("dist_to_", "")
        gdf_proj["distance_to_nearest"] = gdf_proj[distance_cols].min(axis=1)
        
        # Copy results back to original GeoDataFrame
        gdf["nearest_campus"] = gdf_proj["nearest_campus"]
        gdf["distance_to_nearest"] = gdf_proj["distance_to_nearest"]
        
        # Add campus name
        campus_name_map = {code: info["name"] for code, info in self.campuses.items()}
        gdf["nearest_campus_name"] = gdf["nearest_campus"].map(campus_name_map)
        
        logger.info("Nearest campus assignment complete")
        
        return gdf
    
    def get_campus_statistics(self, gdf: gpd.GeoDataFrame) -> pd.DataFrame:
        """
        Calculate statistics by campus.
        
        Args:
            gdf: GeoDataFrame with campus-filtered crime incidents
            
        Returns:
            DataFrame with statistics per campus
        """
        logger.info("Calculating campus statistics...")
        
        if "campus_code" not in gdf.columns:
            logger.warning("No campus_code column found. Applying proximity filter first.")
            gdf = self.filter_by_campus_proximity(gdf)
        
        # Group by campus
        campus_stats = gdf.groupby("campus_code").agg({
            "report_number": "count",
            "crime_category": lambda x: x.value_counts().to_dict(),
        }).reset_index()
        
        campus_stats.columns = ["campus_code", "incident_count", "crime_distribution"]
        
        # Add campus names
        campus_name_map = {code: info["name"] for code, info in self.campuses.items()}
        campus_stats["campus_name"] = campus_stats["campus_code"].map(campus_name_map)
        
        # Reorder columns
        campus_stats = campus_stats[["campus_code", "campus_name", "incident_count", "crime_distribution"]]
        
        logger.info(f"Statistics calculated for {len(campus_stats)} campuses")
        
        return campus_stats
    
    def export_campus_buffers(self, output_path: str) -> None:
        """
        Export campus buffer zones to file.
        
        Args:
            output_path: Path to save the buffer zones (GeoJSON or Shapefile)
        """
        logger.info(f"Exporting campus buffers to {output_path}")
        
        if output_path.endswith(".geojson"):
            self.campus_buffers.to_file(output_path, driver="GeoJSON")
        elif output_path.endswith(".shp"):
            self.campus_buffers.to_file(output_path)
        else:
            raise ValueError("Output format must be .geojson or .shp")
        
        logger.info("Campus buffers exported successfully")

