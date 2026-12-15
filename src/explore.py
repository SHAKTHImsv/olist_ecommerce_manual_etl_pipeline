
import extract as extract

def explore_files():

    datasets = extract.extract_files()

    for name, df in datasets.items():

        print(f"\n========== {name.upper()} ==========")

        # Shape
        print("Shape:", df.shape)

        # Columns
        print("Columns:", df.columns.tolist())

        # Data types and information
        df.info()

        # Missing values
        print("\nMissing Values:")
        print(df.isnull().sum())

        # Duplicate rows
        print("\nDuplicate Rows:", df.duplicated().sum())


if __name__ == "__main__":
    explore_files()
