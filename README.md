# Student Marks Portal - Grade Calculation

A small Python project that calculates a student's grade and checks the code with Flake8 and Pytest.

## Files

- `grade.py` - grade calculation function and sample execution
- `test_grade.py` - four unit tests
- `.github/workflows/python-ci.yml` - GitHub Actions workflow that runs on every push

## Run locally

```bash
python -m pip install pytest flake8
python grade.py
flake8 grade.py test_grade.py
pytest -v
```

## GitHub Actions

Upload or push this project to a GitHub repository. Open the **Actions** tab to view the workflow run.
