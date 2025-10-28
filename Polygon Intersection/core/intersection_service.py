from shapely.geometry import Polygon
import time

def compute_intersection(polygons: list[list[list[float]]]) -> list[list[list[float]]]:
    """
    Compute the intersection of a list of polygons
    Each polygon is a list of [x, y] coordinates
    Returns a list of coordinates representing the intersection polygon.
    """

    if not polygons or len(polygons) < 2:
        raise ValueError("At least two polygons are required")
        
    # Convert polygons to shapely objects
    shapely_polygons = [Polygon(polygon) for polygon in polygons]

    # Add additional sleep time to simulate processing time and test PENDING status in polling intersection results
    time.sleep(10)


    # Compute intersections across all polygons
    intersection = shapely_polygons[0]
    for polygon in shapely_polygons[1:]:
        intersection = intersection.intersection(polygon)
        if intersection.is_empty: 
            # If there's no overlap, return empty list
            return []

    # Convert intersection to list of coordinates (x, y)
    if intersection.geom_type == "Polygon":
        return [list(intersection.exterior.coords)]
    elif intersection.geom_type == "MultiPolygon":
        return [list(polygon.exterior.coords) for polygon in intersection.geoms]
    else:
        # Todo: check if should consider other cases 
        # If intersections are not polygons, return empty list eg, points, lines, etc.
        return []



    

    
