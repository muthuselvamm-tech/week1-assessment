# week1-assessment

Week 1 assessment project (Python, Pandas, Git).

<<<<<<< HEAD
Status: Analysis complete

## Project structure

```
data/        employees.csv (+ raw copy)
notebooks/   analysis.ipynb (Jupyter analysis)
reports/     chennai_employees.txt (grep output)
src/         analysis.py (exported from the notebook)
```

## Setup

1. Clone the repo: `git clone https://github.com/<your-username>/week1-assessment.git`
2. Go into the folder: `cd week1-assessment`
3. Create a virtual environment: `python -m venv venv`
4. Activate it:
   - Windows PowerShell: `venv\Scripts\activate`
   - Git Bash: `source venv/Scripts/activate`
   - Mac/Linux: `source venv/bin/activate`
5. Install packages: `pip install -r requirements.txt`
6. Open the notebook: `jupyter notebook notebooks/analysis.ipynb`
7. Export to Python: `jupyter nbconvert --to script notebooks/analysis.ipynb --output-dir src`

Note: `src/analysis.py` contains the `%timeit` magic, so run it with `ipython src/analysis.py`.

## Summary of findings

1. 8 employees work across 4 departments and 3 cities.
2. Average salary is 58,500 and the median is 56,000.
3. IT is the largest team (3); Finance has the highest average (90,000) and Sales the lowest (41,000).
4. Chennai has the most employees (4 of 8).
5. Highest paid is Karthik (Finance, Mumbai, 90,000); lowest is Arun (Sales, Chennai, 30,000).
=======
Status: Under review
>>>>>>> main
