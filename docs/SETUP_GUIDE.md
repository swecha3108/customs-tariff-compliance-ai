# Setup Guide

How to install, run, and test the AI Customs & Tariff Assistant on Windows (PowerShell).

## 1. Requirements

- Git (git-scm.com)
- Python 3.10 or newer (python.org, tick "Add Python to PATH")
- VS Code (code.visualstudio.com)

Check the installs:

```powershell
git --version
python --version
```

## 2. Get the project

```powershell
git clone https://github.com/swecha3108/customs-tariff-compliance-ai.git
cd customs-tariff-compliance-ai
```

Git commands are case-sensitive: use `clone`, not `Clone`.

## 3. Create the environment and install libraries

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

If activation says "running scripts is disabled", run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

You know it worked when the prompt starts with `(venv)`.

## 4. Run the web app

```powershell
python -m streamlit run app.py
```

The app opens at http://localhost:8501. Try `men's cotton t-shirt` with goods value 1000, freight 100, insurance 20. Expected result: HS code 610910, duty rate 16.5%, duty 184.8. Press Ctrl+C in the terminal to stop it.

## 5. Run the accuracy evaluation

```powershell
python -m src.evaluate
```

This tests the classifier on `data/test_set.csv` and prints top-1 and top-3 accuracy.

## 6. Daily Git routine

```powershell
git checkout main
git pull origin main
git checkout -b feature/name
# write code, save files
git add .
git commit -m "Describe what you did"
git push -u origin feature/name
```

Then on GitHub: Compare & pull request, Create pull request, Merge pull request, Confirm merge. Finally:

```powershell
git checkout main
git pull origin main
```

## 7. Common errors and fixes

| Error | Fix |
|---|---|
| `git: 'Clone' is not a git command` | Use lowercase `git clone` |
| `streamlit is not recognized` | Activate `venv`, or run `python -m streamlit run app.py` |
| `pip list` shows only pip | `requirements.txt` is empty. Add pandas, sentence-transformers, scikit-learn, streamlit and save |
| `No module named src.evaluate` | Run from the main project folder and check that `src/evaluate.py` exists and is saved |
| `FileNotFoundError: data/tariff.csv` | Run commands from the main project folder, not from inside `src` |
| `Author identity unknown` | Run `git config --global user.name "Name"` and `git config --global user.email "email"` |
| Hugging Face symlink or unauthenticated warnings | Harmless, ignore them |
| `New-Item ... already exists` | The file is already there, nothing to fix |

## 8. Project structure

```
customs-tariff-compliance-ai/
  app.py                 Streamlit web interface
  requirements.txt       Libraries to install
  data/
    tariff.csv           Sample tariff (illustrative rates)
    test_set.csv         Test products with correct HS codes
  src/
    classifier.py        Embedding-based HS code classifier
    duty.py              Duty calculator (plain code, no AI)
    evaluate.py          Accuracy evaluation
  docs/                  Screenshots and guides
```

## 9. Future work

- Load the full USITC HTS tariff schedule
- Add a harder test set
- Sanctions and restricted-goods screening
- OCR for invoices and packing lists
- LLM-generated explanations for each classification
