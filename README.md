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

## Prediction service and training data

The current UI extracts features locally and sends them to an Azure hosted scoring service configured in `Phishing website detection using UI/app.py`. Submitted URL features are sent to that external service. Configure the app to use a scoring endpoint you control before relying on it.

The notebook expects `legitimate-urls.csv` and `phishing-urls.csv` in its working directory. Those data files were not included in the supplied archive. Trained model binaries were also left out because they are generated artifacts; the current UI calls the external scoring service rather than loading those files locally.

## Attribution

The README in the supplied archive referenced the original project at [TanayBhadula/phishing-website-detection](https://github.com/TanayBhadula/phishing-website-detection). The archive did not include a license file.

