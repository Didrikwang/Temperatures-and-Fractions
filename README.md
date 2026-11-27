# INF201 Deliverable 4: Temperatures and Fractions

## Structure

```
deliverable_4/
├── .github/workflows/tests.yml   # runs the tests on every push
├── pyproject.toml                # pytest settings (tests/ and src/)
├── requirements.txt
├── notebooks/
│   ├── deliverable_4.ipynb       # design choices, demos, tests, GenAI
│   └── deliverable_4.pdf
├── src/
│   ├── fraction.py               # Fraction class (Task 2)
│   └── temperature.py            # Temperature class (Task 1)
└── tests/
    ├── test_fraction.py
    └── test_temperature.py
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Running the tests

From the repository folder:

```bash
python -m pytest -v                                 # all tests
python -m pytest tests/test_temperature.py -v       # one file
python -m pytest --cov=src --cov-report=term-missing   # with coverage
```
