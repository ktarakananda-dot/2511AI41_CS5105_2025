# 🎓 Student Allocation Tool

A **Streamlit-based web application** for dividing students into groups using multiple distribution strategies. Upload an Excel file with student records and generate balanced groups with a single click.

---

## ✨ Features

- **📤 Excel Upload** — Upload `.xlsx` files with student data (roll number, name, email, branch)
- **🧩 3 Grouping Strategies:**
  - **Uniform Distribution** — Distributes students branch-by-branch, filling groups evenly
  - **Round Robin Distribution** — Cycles through branches, picking one student at a time per group
  - **Sequential Distribution** — Assigns students in sequential order across groups
- **📊 Interactive Preview** — View each group's members in a clean data table
- **⬇️ Excel Export** — Download the complete grouped result as an `.xlsx` file

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/ktarakananda-dot/2511AI41_CS5105_2025.git
cd 2511AI41_CS5105_2025

# Install dependencies
pip install streamlit pandas xlsxwriter openpyxl
```

### Run the App

```bash
streamlit run app2.py
```

The app will open in your default browser at `http://localhost:8501`.

---

## 📁 Excel File Format

Your uploaded file **must** contain the following columns (case-insensitive, extra columns are ignored):

| Column | Description             | Example          |
|--------|-------------------------|------------------|
| Roll   | Student roll number     | `CS101`          |
| Name   | Student full name       | `John Doe`       |
| Gmail  | Student email address   | `john@example.com` |
| Branch | Department / branch     | `CSE`            |

> **Note:** Column headers are normalized automatically (stripped, lowercased), so `Roll`, `ROLL`, and `roll` all work.

---

## 🧠 Grouping Strategies Explained

### 1. Uniform Distribution
- Sorts branches by size (largest first)
- Distributes students branch-by-branch into groups, ensuring each group gets roughly equal numbers
- Best when you want branch diversity in every group

### 2. Round Robin Distribution
- Cycles through branches, taking one student from each branch per round
- Continues until the group reaches its maximum size or branches are exhausted
- Best for creating the most heterogeneous groups possible

### 3. Sequential Distribution
- Simply assigns students in their original order to groups cyclically (student 1 → Group 1, student 2 → Group 2, ...)
- Fastest method, useful for random or pre-shuffled lists

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io/)** — Web UI framework
- **[Pandas](https://pandas.pydata.org/)** — Data manipulation
- **[XlsxWriter](https://xlsxwriter.readthedocs.io/)** — Excel file export
- **[OpenPyXL](https://openpyxl.readthedocs.io/)** — Excel file reading

---

## 📂 Project Structure

```
2511AI41_CS5105_2025/
├── app2.py          # Main Streamlit application
└── README.md        # Project documentation (this file)
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is for educational/academic purposes as part of the course **CS5105** (2511AI41).
