# Phishing Website Detection

A Flask based prototype that extracts URL and webpage features and classifies a submitted URL as phishing or legitimate. The archive also includes a Jupyter notebook with model training experiments.

## Project layout

- `Phishing website detection using UI/` contains the Flask app, feature extraction code, templates, and deployment files.
- `ML_phishing_detection.ipynb` contains model training experiments.
- `requirements.txt` lists the Python dependencies.
- `image/` contains the diagrams and screenshots used by the project.

## Run the web app

Python 3.9 is recommended to match the supplied Dockerfile and pinned dependencies.

From the repository root, create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the app from its directory so Flask can find the templates:

```bash
cd "Phishing website detection using UI"
python app.py
```

Open the local address printed by Flask in your browser.

## Prediction model and training data

The UI extracts URL features and predicts locally with `Phishing website detection using UI/stack_fish.pkl`, the trained classifier supplied in the archive. Keep this model file beside `app.py` when deploying; the app no longer depends on an external Azure scoring endpoint.

The notebook expects `legitimate-urls.csv` and `phishing-urls.csv` in its working directory. Those training data files were not included in the supplied archive.

## Attribution

The README in the supplied archive referenced the original project at [TanayBhadula/phishing-website-detection](https://github.com/TanayBhadula/phishing-website-detection). The archive did not include a license file.

