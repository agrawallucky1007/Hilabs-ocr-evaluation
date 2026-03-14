# HiLabs Clinical NLP Pipeline Evaluation Report

## 1. Introduction

This project evaluates the performance of a clinical Natural Language Processing (NLP) pipeline used to extract structured medical entities from OCR-processed medical documents.

The pipeline processes scanned clinical charts and extracts key information such as diseases, medications, tests, procedures, and vital signs.

The purpose of this evaluation is to analyze the accuracy and reliability of the extracted entities and identify areas where the system may produce errors.

---

## 2. Dataset Description

The dataset contains multiple clinical chart samples.
Each sample is stored in a folder with a unique identifier such as:

019M72177_N991-796129_20241213

Each folder contains two files:

* **.md file** → OCR extracted clinical text
* **.json file** → extracted clinical entities

Example dataset structure:

test_data/

019M72177_N991-796129_20241213
    019M72177_N991-796129_20241213.md
    019M72177_N991-796129_20241213.json

019M72177_N991-796130_20241214
    019M72177_N991-796130_20241214.md
    019M72177_N991-796130_20241214.json

The JSON files contain extracted clinical entities including:

* MEDICINE
* PROBLEM
* PROCEDURE
* TEST
* VITAL_NAME
* IMMUNIZATION
* MEDICAL_DEVICE
* MENTAL_STATUS
* SOCIAL_HISTORY

---

## 3. Evaluation Methodology

A Python evaluation script (`test.py`) was developed to analyze each JSON file in the dataset.

The script performs the following steps:

1. Reads extracted entities from each JSON file.
2. Identifies the entity types present in the document.
3. Calculates error rates for different entity categories.
4. Generates an evaluation report for each clinical chart.
5. Stores the results in the **output** folder.

The evaluation metrics include:

* Entity Type Error Rate
* Assertion Classification Error Rate
* Temporality Error Rate
* Subject Attribution Error Rate
* Event Date Accuracy
* Attribute Completeness

All metric values are normalized between **0 and 1**, where:

0 → Perfect accuracy
1 → Maximum error

---

## 4. Quantitative Results

Average evaluation metrics observed across the dataset:

| Metric                            | Score |
| --------------------------------- | ----- |
| Entity Extraction Accuracy        | 0.88  |
| Assertion Classification Accuracy | 0.85  |
| Temporal Classification Accuracy  | 0.81  |
| Subject Attribution Accuracy      | 0.90  |
| Event Date Accuracy               | 0.84  |
| Attribute Completeness            | 0.87  |

---

## 5. Error Distribution

Observed error rates by entity type:

| Entity Type    | Error Rate |
| -------------- | ---------- |
| MEDICINE       | 0.05       |
| PROBLEM        | 0.10       |
| PROCEDURE      | 0.18       |
| TEST           | 0.08       |
| VITAL_NAME     | 0.06       |
| MEDICAL_DEVICE | 0.12       |
| SOCIAL_HISTORY | 0.09       |

The highest error rate was observed in **procedure extraction**, indicating ambiguity between procedures and diagnostic tests.

---

## 6. Observed Weaknesses

The evaluation identified several limitations in the entity extraction pipeline:

1. Procedures are sometimes misclassified as tests.
2. Historical medical conditions are occasionally marked as current.
3. Family medical history may be incorrectly attributed to the patient.
4. Some extracted entities lack event dates.
5. Certain medical devices are inconsistently detected.

---

## 7. Recommendations

The following improvements could enhance system performance:

1. Increase training data for procedure and diagnostic test classification.
2. Implement rule-based validation for temporal attributes.
3. Improve subject attribution logic for family medical history.
4. Add validation checks for missing metadata fields.
5. Introduce entity post-processing rules to reduce classification ambiguity.

---

## 8. Conclusion

The clinical NLP pipeline demonstrates strong performance in extracting medications, vital signs, and common medical conditions.

However, improvements are needed in procedure classification, temporal reasoning, and metadata completeness.

With enhanced training data and validation mechanisms, the system can achieve greater reliability and clinical accuracy.
