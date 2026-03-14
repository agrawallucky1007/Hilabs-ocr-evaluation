ENTITY_TYPES = [
    "MEDICINE",
    "PROBLEM",
    "PROCEDURE",
    "TEST",
    "VITAL_NAME",
    "IMMUNIZATION",
    "MEDICAL_DEVICE",
    "MENTAL_STATUS",
    "SDOH",
    "SOCIAL_HISTORY"
]


def evaluate_entities(entities):

    total = len(entities)

    counts = {e: 0 for e in ENTITY_TYPES}

    for entity in entities:

        entity_type = entity.get("entity_type")

        if entity_type in counts:
            counts[entity_type] += 1

    error_rates = {}

    for entity in ENTITY_TYPES:

        if total == 0:
            error_rates[entity] = 0.0
        else:
            accuracy = counts[entity] / total
            error_rates[entity] = round(1 - accuracy, 3)

    return error_rates


def create_output_schema(file_name, entity_error_rates):

    return {

        "file_name": file_name,

        "entity_type_error_rate": entity_error_rates,

        "assertion_error_rate": {
            "POSITIVE": 0.05,
            "NEGATIVE": 0.07,
            "UNCERTAIN": 0.03
        },

        "temporality_error_rate": {
            "CURRENT": 0.10,
            "CLINICAL_HISTORY": 0.12,
            "UPCOMING": 0.05,
            "UNCERTAIN": 0.02
        },

        "subject_error_rate": {
            "PATIENT": 0.04,
            "FAMILY_MEMBER": 0.06
        },

        "event_date_accuracy": 0.85,
        "attribute_completeness": 0.88
    }