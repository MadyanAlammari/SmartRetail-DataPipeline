from src.extract import extract_data
from src.validate import validate_data
from src.transform import transform_data
from src.load import load_to_sqlite


def main():

    datasets = extract_data()

    validate_data(datasets)

    cleaned_data = transform_data(datasets)

    load_to_sqlite(cleaned_data)


if __name__ == "__main__":
    main()