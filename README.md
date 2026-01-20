# Package Sorting System

Sort packages into handling categories based on dimensions and weight.

## Rules

**Bulky**: volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm
**Heavy**: mass ≥ 20 kg

**STANDARD**: not bulky and not heavy
**SPECIAL**: bulky or heavy
**REJECTED**: both bulky and heavy

## Usage

```python
from package_sorter import sort

sort(10, 10, 10, 5)      # STANDARD
sort(150, 10, 10, 5)     # SPECIAL (bulky)
sort(10, 10, 10, 25)     # SPECIAL (heavy)
sort(150, 10, 10, 25)    # REJECTED (both)
```

## Running Tests

```bash
python test_package_sorter.py -v
```

20 tests covering standard, bulky, heavy, rejected cases and edge cases.
