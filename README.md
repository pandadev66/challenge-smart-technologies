# Package Sorting – Smarter Technology Robotic Arm

A Python solution for the Smarter Technology robotic-arm coding challenge.  
The `sort()` function dispatches packages to the correct stack based on their volume and mass.

---

## 📦 Dispatch Rules

| Condition                     | Stack        |
| ----------------------------- | ------------ |
| Neither bulky nor heavy       | **STANDARD** |
| Bulky **or** heavy (not both) | **SPECIAL**  |
| Bulky **and** heavy           | **REJECTED** |

**Bulky** — volume ≥ 1,000,000 cm³ **or** any single dimension ≥ 150 cm  
**Heavy** — mass ≥ 20 kg

---

## 🚀 Quick Start

### 1. Clone / open the project

```bash
cd "challenge-smart-technologies"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run tests

```bash
pytest -v
```

Expected output — all tests pass:

```
test_main.py::test_standard_small_package             PASSED
test_main.py::test_standard_boundary_below_volume     PASSED
...
========================= 22 passed in 0.XXs =========================
```

---

## 🔧 Usage

```python
from main import sort

print(sort(10, 10, 10, 1))       # STANDARD
print(sort(100, 100, 100, 10))   # SPECIAL  (bulky by volume)
print(sort(10, 10, 10, 20))      # SPECIAL  (heavy)
print(sort(200, 10, 10, 25))     # REJECTED (bulky + heavy)
```

---

## 📁 Project Structure

```
challenge-smart-technologies/
├── main.py           # sort() function
├── test_main.py      # pytest test suite (22 tests)
├── requirements.txt  # pytest dependency
└── README.md
```

---

## ✅ Evaluation Checklist

- [x] Correct sorting logic
- [x] Clean, typed, documented code
- [x] Edge-case & boundary handling
- [x] Full test coverage (standard / special / rejected / floats / invalid inputs)
