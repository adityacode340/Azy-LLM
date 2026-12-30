
# Azy-LLM

A collaborative repository for the development of
LLM-related components and supporting modules.

## Project Overview

This repository serves as the central workspace
for the Azy-LLM development team.

## Objectives

- Organize project code and modules.
- Support collaborative development.
- Maintain consistent coding practices.
- Include appropriate documentation and tests.

## Project Structure

Project structure and module responsibilities
will be documented as development progresses.

## Development Guidelines

- Use Git branches for individual tasks.
- Write clear and descriptive commit messages.
- Test changes before submitting them.
- Submit changes through Pull Requests.
- Request code review before merging.

## Contributors

Development contributions are maintained
by the Azy-LLM team.

## Repository Structure

```text
Azy-LLM/
├── configs/
│   └── data.yaml
├── docs/
├── src/
│   └── azy_llm/
│       └── data/
│           ├── loader.py
│           ├── preprocessing.py
│           └── validation.py
├── tests/
│   └── data/
│       ├── test_loader.py
│       ├── test_preprocessing.py
│       └── test_validation.py
├── .gitattributes
├── .gitignore
├── pyproject.toml
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd Azy-LLM
```

### 2. Install dependencies

```bash
python -m pip install -e ".[dev]"
```

### 3. Run tests

```bash
python -m pytest -v
```

## Data Module

The initial data module provides:

- **Loader:** Loads CSV datasets using pandas.
- **Preprocessing:** Removes duplicate rows and missing values.
- **Validation:** Checks for empty datasets and duplicate column names.

## Configuration

Data-related settings are maintained in `configs/data.yaml`.

## Development Workflow

1. Create a feature branch.
2. Implement your changes.
3. Run automated tests.
4. Submit a Pull Request.
5. Get the changes reviewed before merging.