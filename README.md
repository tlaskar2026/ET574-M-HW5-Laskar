# ET574-M-HW5-Laskar

## Project Description
This project is a Python desktop application that analyzes phishing and legitimate websites using a real-world cybersecurity dataset from the UCI Machine Learning Repository.

The application uses NumPy and Pandas to analyze the data, Matplotlib to display a graph, and wxPython to create a graphical user interface.

## Features
- Loads a cybersecurity dataset.
- Counts phishing and legitimate websites.
- Uses NumPy and Pandas for data analysis.
- Displays a bar chart using Matplotlib.
- Provides a desktop interface using wxPython.
- Includes basic error handling.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- wxPython
- liac-arff

## Installation

Install the required libraries by running:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Make sure the required libraries are installed.
4. Run the following command in the terminal:

```bash
python gui.py
```

5. Click the **Analyze Dataset and Show Graph** button to view the results and graph.

## Dataset Information

**Dataset:** Phishing Websites

**Source:** UCI Machine Learning Repository

**Dataset Link:** https://archive.ics.uci.edu/dataset/327/phishing+websites

The dataset contains 11,055 website records and 31 columns, including website features and a classification result.

- `1` represents a legitimate website.
- `-1` represents a phishing website.

The project analyzes the number of phishing and legitimate websites in the dataset.