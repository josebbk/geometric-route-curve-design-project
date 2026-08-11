# Geometric Route Curve Design Project

This project is designed to support the teaching and practical application of *route surveying* techniques, specifically the geometric design and computation of **horizontal circular curves**. It targets university-level civil engineering students and instructors for educational use, as well as professional use in preliminary design.

* Modular structure for **Simple**, **Compound**, and **Reverse** curves
* Helps students **visualize** geometry and **interpret** staking tables

* Built using **Python + Tkinter** GUI
* Real-time diagram plotting with **Matplotlib**
* **Staking table generation** with computed deflections, chords, and stations

This application is designed to accompany topics covered in:
* **Surveying I & II**
* **Transportation Geometric Design**
* **Highway Engineering**
* **Civil CAD Lab Practice**

### Workflow:
1. **Curve Selection**: Choose curve type to study/design
3. **Parameter Input**: Enter geometric and stationing data
4. **Computation**: App calculates all relevant quantities
5. **Graphical Visualization**: Curve and key points are drawn
6. **Staking Table Generation**: For practical layout

Each module (Simple, Compound, Reverse) corresponds to an individual chapter in route surveying syllabi, helping bridge the gap between formulas and field layout.

### ● Simple Curve
* Radius (R)
* Central angle (Δ)
* PI station
* Azimuth of back tangent

### ● Compound Curve
* Two radii (R1, R2)
* Two angles (Δ1, Δ2)
* Shared tangent point

### ● Reverse Curve
* Two curves in **opposite directions**
* Common deflection angle
* Useful for S-curve transitions

### Technical Requirements:
* Python 3.7+
* Required libraries:
* `matplotlib`
* `tkinter`
* `pandas`
* `reportlab`
* `Pillow`

This project is open-source for academic and educational purposes. Commercial use or distribution requires permission.

*This project makes classical civil engineering knowledge interactive, accessible, and professionally usable — ideal for modern classroom instruction and project design.*
