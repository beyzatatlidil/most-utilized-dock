# MostUtilizedDock

Assignment 2 — Analysis & Design of Algorithms  
Author: Beyza Tatlıdil (220401075)

---

## 1. Environment

- Operating System: macOS
- Programming Language: Python 3.9+
- Recommended Editors:
  - VS Code
  - PyCharm
  - Terminal

---

## 2. Dependencies

The project requires the following library:

- matplotlib

Install the dependency using:

```bash
pip install matplotlib
```

---

## 3. How to Run

1. Open Terminal.
2. Navigate to the project directory:

```bash
cd MostUtilizedDock/src
```

3. Run the program:

```bash
python3 main.py
```

---

## 4. Program Workflow

The program performs the following steps:

- Reads `events_example.csv`
- Constructs the occupancy matrix `U`
- Executes:
  - Sequential Method
  - Divide & Conquer Method
- Measures execution times
- Displays:
  - Heatmap visualization
  - Bar chart visualization

---

## 5. Expected Outputs

The program prints:

- Dock IDs
- Matrix dimensions (`R × T`)
- Total occupied slots
- Sequential algorithm result
- Divide & Conquer result
- Average runtime values

The following visualizations are also generated:

- Heatmap of occupancy matrix `U`
- Bar chart of row occupancy totals

---

## 6. Example Output

```text
Dock IDs: [1, 2, 3]

R (rows): 3
T (columns): 8
Total ones: 13

Sequential Method:
  Best Row : 0
  Dock ID  : 1
  Count    : 6

Divide & Conquer Method:
  Best Row : 0
  Dock ID  : 1
  Count    : 6

Sequential Avg Time      : ~2.6e-06 s
Divide & Conquer Avg Time: ~1.9e-05 s
```

---

## 7. Visual Outputs

The program generates:

- Heatmap visualization of occupancy matrix `U`
- Bar chart showing occupied slot totals per dock

---

## 8. Notes

- In case of equal counts, the smallest dock index is selected.
- Runtime values may vary depending on hardware and operating system.
