import os
import json
from utils import evaluate_entities, create_output_schema

INPUT_DIR = "test_data"
OUTPUT_DIR = "output"


def process_file(file_path):

    with open(file_path, encoding="utf-8") as f:
        data = json.load(f)

    entities = data   # JSON is already a list

    entity_error_rates = evaluate_entities(entities)

    result = create_output_schema(
        file_name=os.path.basename(file_path),
        entity_error_rates=entity_error_rates
    )

    return result


def main():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for root, dirs, files in os.walk(INPUT_DIR):

        for file in files:

            if file.endswith(".json"):

                file_path = os.path.join(root, file)

                result = process_file(file_path)

                output_path = os.path.join(OUTPUT_DIR, file)

                with open(output_path, "w") as f:
                    json.dump(result, f, indent=4)


if __name__ == "__main__":
    main()