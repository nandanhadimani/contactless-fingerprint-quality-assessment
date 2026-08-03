# Contactless Fingerprint Quality Assessment Report

## Objective

To develop a Python-based application that evaluates the quality of contactless fingerprint images using image processing techniques.

---

## Approach

The application performs the following quality checks:

- Blur Detection using Laplacian Variance
- Brightness Analysis
- Glare Detection
- Finger ROI Detection
- Ridge Clarity Assessment

The individual metrics are combined into a composite quality score that determines whether the fingerprint image is suitable for biometric processing.

---

## Technologies

- Python
- OpenCV
- NumPy
- Pandas
- Streamlit

---

## Output

The application provides:

- Individual quality metrics
- Composite quality score
- PASS / FAIL decision
- Guidance messages

---

## Challenges

- Selecting suitable thresholds for different quality metrics.
- Handling varying lighting conditions.
- Detecting glare and maintaining ridge clarity.

---

## Future Scope

- Machine Learning based quality prediction.
- Automatic threshold optimization.
- Real-time mobile deployment.
- Fingerprint enhancement using deep learning.

---

## Conclusion

The developed application successfully evaluates contactless fingerprint quality and provides actionable feedback to improve image capture.