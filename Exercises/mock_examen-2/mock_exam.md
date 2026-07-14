### Mock Exam Assignment: Data Filtering and Python Project Cleanup

#### Objective:

The objective of this assignment is to test your ability to filter data using higher-order functions and to clean up and upgrade a Python project using static code analysis tools.

#### Part 1: Data Filtering

You are given a dataset containing information about various computer models. Your task is to filter this dataset based on specific criteria using higher-order functions in Python.

**Dataset Description:**

- The dataset is inside data.txt

**Filter Criteria:**

```python
custom_filter_criteria = {
    "ram": 128,
    "min_processor_speed": 4.0,
    "min_hard_disk": 2048
}
```

**Tasks:**

1. Write a Python function called `filter_computers`.
2. Use higher-order functions like `filter` and `lambda` to implement the filtering logic.
3. Ensure the function returns a single result based on the given criteria.

**Example Usage:**

```python
filtered_computers = filter_computers(dataset, custom_filter_criteria)
print(filtered_computers)
```

#### Part 2: Python Project Cleanup

You are provided with a Python project `typing-speed-game` that needs to be cleaned up and upgraded.

**Tasks:**

1. Setup Pylint
2. Setup SonarQube
3. Code Refactoring
4. Documentation

#### Submission Guidelines:

- Submit the filtered dataset result from Part 1.
- Submit the refactored Python scripts along with the reports.
- Include a brief report summarizing the changes made and the rationale behind them.
- Submit the updated project documentation.

#### Evaluation Criteria:

- Correctness and efficiency of the data filtering implementation.
- Thoroughness of the static code analysis and refactoring process.
- Adherence to coding standards and best practices.
- Quality and completeness of the project documentation.