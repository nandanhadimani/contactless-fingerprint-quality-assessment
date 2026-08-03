import os
import cv2
import pandas as pd

from quality_assessment import quality_gate

DATASET_PATH = "test_dataset"

results = []

for category in os.listdir(DATASET_PATH):

    category_path = os.path.join(DATASET_PATH, category)

    if not os.path.isdir(category_path):
        continue

    for image_name in os.listdir(category_path):

        image_path = os.path.join(category_path, image_name)

        image = cv2.imread(image_path)

        if image is None:
            continue

        result = quality_gate(image)

        results.append({
            "Category": category,
            "Image": image_name,
            "Blur Score": result["blur"]["blur_score"],
            "Brightness": result["brightness"]["brightness_score"],
            "Glare %": result["glare"]["glare_percentage"],
            "Finger Coverage": result["roi"]["finger_coverage"],
            "Ridge Score": result["ridge"]["ridge_score"],
            "Composite Score": result["composite_score"],
            "Passed": result["passed"]
        })

df = pd.DataFrame(results)

print(df)

df.to_csv("results.csv", index=False)

print("\nResults saved to results.csv")