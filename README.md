HackArena 3.0 – Geometry Quality Assurance System

Problem Statement:
In cartographic systems, invalid geometries can cause rendering errors
and software crashes. Manual quality checks are time-consuming.

Solution:
This project implements an automated quality assurance check to validate
polygon geometries by verifying whether they are properly closed.

How It Works:
1. Reads polygon geometry from a WKT file
2. Extracts coordinate points from the geometry
3. Checks whether the first and last coordinates match
4. Generates a clear validation report indicating VALID or INVALID status

Input:
- WKT polygon files (valid and invalid examples)

Output:
- Console-based structured QA report
- Text-based validation report file

Technology Used:
- Python

Test Cases:
- Invalid Polygon: Detected and reported correctly
- Valid Polygon: Verified and reported successfully

Future Enhancements:
- Detect self-intersections
- Detect overlapping geometries
- Extend to line and multi-polygon validation
- Integrate ML-based anomaly detection
