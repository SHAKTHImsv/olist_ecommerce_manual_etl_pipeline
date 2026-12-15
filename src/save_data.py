
import os
from clean import clean_all


def save_cleaned_data():

    # Step 1: Run the cleaning process
    cleaned_data = clean_all()

    # Step 2: Define processed data folder
    output_folder = "../data/processed"

    # Step 3: Create folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Step 4: Save all cleaned datasets
    for dataset_name, dataframe in cleaned_data.items():

        file_path = os.path.join(
            output_folder,
            f"{dataset_name}.csv"
        )

        dataframe.to_csv(file_path, index=False)

        print(f"Saved: {file_path} | Shape: {dataframe.shape}")

    print("\nALL CLEANED DATASETS SAVED SUCCESSFULLY!")


if __name__ == "__main__":
    save_cleaned_data()
