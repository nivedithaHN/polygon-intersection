import pytest
from shapely.geometry import Polygon
from core.intersection_service import compute_intersection

# --- Helper for geometric comparison ---
def assert_polygon_equal(coords_list, expected_coords, tol=1e-6):
    """Compare two polygons geometrically, ignoring vertex order and float noise."""
    actual_poly = Polygon(coords_list)
    expected_poly = Polygon(expected_coords)
    # Use equals() which checks geometric equality regardless of vertex order
    assert actual_poly.equals(expected_poly), \
        f"Expected {expected_poly.wkt}, got {actual_poly.wkt}"
    # Also check that areas are approximately equal for added confidence
    assert abs(actual_poly.area - expected_poly.area) < tol, \
        f"Area mismatch: expected {expected_poly.area}, got {actual_poly.area}"


# --- Test cases ---

def test_valid_overlap():
    polys = [
        [[0,0],[0,2],[2,2],[2,0],[0,0]],
        [[1,1],[1,3],[3,3],[3,1],[1,1]]
    ]
    result = compute_intersection(polys)
    # Expect a 1x1 square from (1,1) to (2,2)
    expected = [[1,1],[1,2],[2,2],[2,1],[1,1]]
    assert len(result) == 1
    assert_polygon_equal(result[0], expected)

def test_no_overlap_returns_empty():
    polys = [
        [[0,0],[0,1],[1,1],[1,0],[0,0]],
        [[2,2],[2,3],[3,3],[3,2],[2,2]]
    ]
    result = compute_intersection(polys)
    assert result == []

def test_polygon_inside_polygon():
    outer = [[0,0],[0,5],[5,5],[5,0],[0,0]]
    inner = [[2,2],[2,3],[3,3],[3,2],[2,2]]
    result = compute_intersection([outer, inner])
    assert len(result) == 1
    assert_polygon_equal(result[0], inner)

def test_partial_overlap_rectangle():
    polys = [
        [[0,0],[0,4],[4,4],[4,0],[0,0]],
        [[2,-1],[2,3],[5,3],[5,-1],[2,-1]]
    ]
    result = compute_intersection(polys)
    expected = [[2,0],[2,3],[4,3],[4,0],[2,0]]
    assert len(result) == 1
    assert_polygon_equal(result[0], expected)

def test_invalid_polygon_raises():
    with pytest.raises(ValueError):
        compute_intersection([[[0,0],[1,1],[2,2]]]) 