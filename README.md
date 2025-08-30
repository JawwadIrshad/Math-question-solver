# 📘 Math Operations CLI (SymPy Powered)

This project is an **interactive Python CLI tool** built with [SymPy](https://www.sympy.org/) that helps perform a wide range of mathematical operations.  
It’s designed for **students, engineers, and math enthusiasts** who want to quickly compute derivatives, integrals, Taylor series, limits, vector operations, and more.

---

## ✨ Features

The program covers major topics in calculus and analytic geometry:

1. **Techniques of Differentiation**  
   - Chain Rule  
   - Implicit Differentiation  

2. **Extreme Values of Functions**  
   - First and Second Derivative Test  
   - Extreme values of multivariable functions (with Hessian test)  

3. **Partial Derivatives & Fractions**  
   - Compute ∂f/∂x, ∂f/∂y, ∂f/∂z  
   - Integrating rational functions using partial fractions  

4. **Taylor & Maclaurin Series Expansion**  

5. **Indeterminate Forms & L'Hôpital's Rule**  

6. **Integration**  
   - Indefinite and Definite Integration  

7. **Vector Operations**  
   - Direction Angles, Cosines, Ratios  
   - Line equations (parametric)  
   - Plane and Sphere equations  
   - Dot & Cross product  
   - Magnitude of vectors  

8. **3D Rectangular Coordinates**  
   - Distance between points  
   - Midpoint of a line segment  

9. **Area & Volume Calculations**  
   - Area between two curves  
   - Volumes by slicing (Disks/Washers)  
   - Volumes by cylindrical shells  
   - Length of plane curves  
   - Surface area of revolution  

---

## 🛠️ Installation

1. Clone this repository:

```bash
git clone https://github.com/JawwadIrshad/Math-question-solver.git

cd Math question solver
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

3. Install dependencies:

```bash
pip install sympy
```

---

## ▶️ Usage

Run the program:

```bash
python cc6a1edd-47e2-4949-984d-a3a327b88d29.py
```

Follow the interactive menu to select mathematical operations:

```
============================================================
Choose a topic:
1. Techniques of Differentiation
2. Extreme values of a function
3. Partial Derivatives
4. Taylor and Maclaurin Series
5. Indeterminate forms and L'Hopital's Rule
6. Integration
7. Vector Operations
8. Rectangular Coordinates in 3-Space
9. Area and Volume Topics
10. Exit
============================================================
```

Example:

- Input: `1 → 1 → sin(x**2)`  
- Output: Chain Rule derivative: `2*x*cos(x**2)`

---

## 📂 Project Structure

```
math-operations-cli/
│
├── cc6a1edd-47e2-4949-984d-a3a327b88d29.py   # Main program
├── README.md                                # Project documentation
```

---

## 📜 License

This project is open-source. You can modify and use it for educational purposes.
