import os

# File to check
file_name = "Bad shape.wkt"

# Get full path to the file
base_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_path, "Input Data", file_name)

# Read WKT file
with open(file_path, "r") as file:
    wkt_text = file.read().strip()

# Extract coordinates manually (no shapely)
coords_text = wkt_text.replace("POLYGON ((", "").replace("))", "")
coords_list = coords_text.split(",")

points = []
for item in coords_list:
    x, y = item.strip().split()
    points.append((float(x), float(y)))

# Check if polygon is closed
is_closed = points[0] == points[-1]

# Print neat report
print("\n--------------------------------")
print("GEOMETRY QUALITY CHECK REPORT")
print("--------------------------------")
print(f"File Name       : {file_name}")
print("Geometry Type   : Polygon")
print("Check Performed : Polygon Closure")

if is_closed:
    print("Status          : ✅ VALID")
    print("Reason          : Polygon is properly closed")
else:
    print("Status          : ❌ INVALID")
    print("Reason          : First and last coordinates do not match")

print("--------------------------------\n")
