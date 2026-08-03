# Contactless Fingerprint Quality Assessment

## Overview

This project evaluates the quality of contactless fingerprint images using Python and OpenCV. It analyzes multiple quality metrics and provides a composite quality score along with recommendations for improving image capture.

---

## Features

- Blur Detection
- Brightness Analysis
- Glare Detection
- Finger ROI Detection
- Ridge Clarity Analysis
- Composite Quality Score
- PASS / FAIL Decision
- Guidance Messages
- Batch Testing
- Streamlit Web Application

---

## Technologies Used

- Python 3.13
- OpenCV
- NumPy
- Pandas
- Streamlit
- Pillow

---

## Project Structure

```
contactless-fingerprint-qc/

│── quality_assessment.py
│── quality_app.py
│── test_quality.py
│── requirements.txt
│── README.md
│── results.csv
│── test_dataset/
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run Streamlit App

```bash
streamlit run quality_app.py
```

---

## Run Batch Testing

```bash
python test_quality.py
```

---

## Output

The application provides:

- Blur Score
- Brightness Score
- Glare Percentage
- Finger Coverage
- Ridge Score
- Composite Quality Score
- PASS / FAIL Result
- Guidance Messages

Batch testing generates:

```
results.csv
```

---

## Future Improvements

- Adaptive threshold selection
- Better ridge enhancement
- Improved ROI segmentation
- Deep Learning based quality assessment
- Performance optimization

---

## Author

**Nandan Hadimani**