import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


class PhishingDataAnalyzer:

    def __init__(self, filename="dataset.csv"):
        self.filename = filename
        self.data = None

    # Load the dataset
    def load_data(self):
        try:
            self.data = pd.read_csv(self.filename)

            if "Result" not in self.data.columns:
                raise ValueError("Result column is missing!")

            print("Dataset loaded successfully!")

        except FileNotFoundError:
            print("Error: Dataset file not found!")

        except ValueError as error:
            print("Error:", error)

    # Count legitimate and phishing websites
    def analyze_data(self):
        if self.data is None:
            print("Please load the dataset first!")
            return None

        values, counts = np.unique(
            self.data["Result"],
            return_counts=True
        )

        results = {}

        for value, count in zip(values, counts):
            if value == 1:
                results["Legitimate"] = count
            elif value == -1:
                results["Phishing"] = count

        results["Total Websites"] = sum(results.values())
        
        return results

    
    # Create a bar chart
    def plot_data(self):

        results = self.analyze_data()

        if results is None:
            return

        websites = list(results.keys())
        counts = list(results.values())

        plt.figure(figsize=(8, 5))

        plt.bar(websites, counts)

        plt.title("Phishing vs Legitimate Websites")
        plt.xlabel("Website Type")
        plt.ylabel("Number of Websites")

        plt.tight_layout()
        plt.show()



# Run the analysis
if __name__ == "__main__":

    analyzer = PhishingDataAnalyzer()

    analyzer.load_data()

    results = analyzer.analyze_data()

    if results is not None:
        print("\nWebsite Analysis Results")

        for website, count in results.items():
            print(website, ":", count)

        analyzer.plot_data()
