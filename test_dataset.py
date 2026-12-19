
import pandas as pd

data = {

    "element": [
        "Only 2 left in stock",
        "Normal product description",
        "Free delivery available",
        "Hidden service fee",
        "Customer reviews",
        "Limited time offer",
        "Normal checkout button",
        "Normal delivery information"
    ],

    "actual_label": [
        1, 0, 0, 1, 0, 1, 0, 0
    ],

    "predicted_label": [
        1, 0, 1, 1, 0, 1, 0, 1
    ]
}

df = pd.DataFrame(data)

print("\n========== LABELED TEST DATASET ==========")

print(df.to_string(index=False))

# Save dataset
df.to_csv(
    "reports/labeled_test_dataset.csv",
    index=False
)

print("\nDataset saved successfully!")
