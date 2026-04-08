# LinkedIn Voyager Profile Normalizer

## 📌 Overview

This project is a Python utility that normalizes messy, partially complete LinkedIn Voyager-style profile JSON data into a clean, consistent, and structured format.

It is designed to handle real-world issues such as:

* Missing fields
* Null values
* Extra whitespace
* Inconsistent data structures
* Partial or nested objects

The output is a deterministic JSON format suitable for downstream systems like search, analytics, or machine learning.

---

## 📁 Project Structure

```
linkedin-normalizer/
│
├── input/                 # Raw JSON profile files
│   ├── sample1.json
│   ├── sample2.json
│
├── output/                # Normalized output files
│
├── normalizer.py          # Main script
├── test_normalizer.py     # Unit tests
└── README.md              # Documentation
```

---

## ⚙️ Features

* Cleans and normalizes all string fields
* Handles null and missing values safely
* Converts invalid arrays to empty lists
* Generates LinkedIn URLs when missing
* Extracts current role intelligently
* Normalizes positions and education data
* Builds a searchable `profile_text`
* Ensures script never crashes on bad input

---

## 🧠 Normalization Rules

* Trim and collapse whitespace in all strings
* Convert `null` text fields to empty strings `""`
* Convert `null` arrays to empty lists `[]`
* Build `linkedin_url` using:

  ```
  https://www.linkedin.com/in/<public_identifier>/
  ```
* Construct `full_name` from `first_name + last_name`
* Split `full_name` if first/last names are missing
* Identify current role:

  * A position is current if `date_range.end` is `null` or missing
* Extract:

  * `current_role_title`
  * `company_name`
* Generate `profile_text`:

  * Concatenation of all relevant fields
  * Converted to lowercase

---

## ▶️ How to Run

### 1. Setup

Make sure you have Python installed (Python 3.7+ recommended)

---

### 2. Add Input Files

Place your raw LinkedIn-style JSON files inside:

```
input/
```

---

### 3. Run the Script

```
python normalizer.py
```

---

### 4. Output

Normalized files will be generated inside:

```
output/
```

Each output file corresponds to its input file.

---

## 🧪 Running Tests

To run unit tests:

```
python -m unittest test_normalizer.py
```

---

## 🧾 Example Input

```json
{
  "first_name": "  Ayush ",
  "last_name": "Jha",
  "headline": " Software Engineer ",
  "positions": [
    {
      "title": " Intern ",
      "company_name": " Google ",
      "date_range": { "end": null }
    }
  ]
}
```

---

## ✅ Example Output

```json
{
  "first_name": "Ayush",
  "last_name": "Jha",
  "headline": "Software Engineer",
  "current_role_title": "Intern",
  "company_name": "Google"
}
```

---

## 🚧 Edge Cases Handled

* Missing keys (`data.get()` used safely)
* `null` values
* Empty arrays
* Partial objects
* Invalid nested structures
* Incomplete names
* Missing URLs

---

## 📦 Dependencies

* Python Standard Library only:

  * `os`
  * `json`
  * `unittest`

No external libraries required.

---

## 🎯 Use Cases

* Resume/Profile parsing
* Candidate search systems
* Data cleaning pipelines
* AI/ML preprocessing
* Recruitment tools

---

## 🧑‍💻 Author

Ayush Jha

---

## 🚀 Future Improvements

* CLI arguments (input/output paths)
* Logging system
* Batch processing with progress tracking
* API version (Flask/FastAPI)
* Docker support

---

## 📄 License

This project is for educational and demonstration purposes.
