import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sas

class SalesDataAnalyzer:

    def __init__(self):
        self.df = None
        print("Analyzer Initialized ✅")

    def __del__(self):
        print("Program Closed ✅")

    # ===============================
    # LOAD DATA
    # ===============================
    def load_data(self, file_path):
        try:
            self.df = pd.read_csv(file_path)
            print("Dataset loaded successfully!\n")
        except Exception as e:
            print("Error loading file:", e)

    # ===============================
    # EXPLORE DATA
    # ===============================
    def explore_data(self):
        if self.df is not None:
            print("First 5 rows:\n", self.df.head())
            print("\nDataset Info:\n")
            print(self.df.info())
            print("\nSummary Statistics:\n", self.df.describe())
        else:
            print("Load dataset first!")

    # ===============================
    # CLEAN DATA
    # ===============================
    def clean_data(self):
        if self.df is not None:
            print("Missing Values:\n", self.df.isnull().sum())
            self.df.fillna(self.df.mean(numeric_only=True), inplace=True)
            print("Missing values handled!")
        else:
            print("Load dataset first!")

    # ===============================
    # MATHEMATICAL OPERATIONS
    # ===============================
    def mathematical_operations(self):
        if self.df is not None:
            numeric_cols = self.df.select_dtypes(include=np.number)
            print("Column-wise Sum:\n", numeric_cols.sum())
            print("Column-wise Mean:\n", numeric_cols.mean())
        else:
            print("Load dataset first!")

    # ===============================
    # SEARCH, SORT, FILTER
    # ===============================
    def search_sort_filter(self):
        if self.df is not None:
            col = input("Enter column name to sort by: ")
            if col in self.df.columns:
                print(self.df.sort_values(by=col).head())
            else:
                print("Column not found!")
        else:
            print("Load dataset first!")

    # ===============================
    # STATISTICS
    # ===============================
    def statistical_analysis(self):
        if self.df is not None:
            print("Standard Deviation:\n", self.df.std(numeric_only=True))
            print("Variance:\n", self.df.var(numeric_only=True))
        else:
            print("Load dataset first!")

    # ===============================
    # PIVOT TABLE
    # ===============================
    def create_pivot_table(self):
        if self.df is not None:
            print("Available columns:", self.df.columns)
            index = input("Enter index column: ")
            values = input("Enter values column: ")
            if index in self.df.columns and values in self.df.columns:
                pivot = pd.pivot_table(self.df, index=index, values=values, aggfunc="sum")
                print(pivot)
            else:
                print("Invalid columns!")
        else:
            print("Load dataset first!")

    # ===============================
    # VISUALIZATION
    # ===============================
    def visualize_data(self):
        if self.df is not None:
            numeric_cols = self.df.select_dtypes(include=np.number).columns

            print("Numeric columns:", numeric_cols)
            col = input("Enter numeric column to visualize: ")

            if col in numeric_cols:

                # Line Plot
                plt.figure()
                plt.plot(self.df[col])
                plt.title("Line Plot")
                plt.savefig("line_plot.png")
                plt.show()

                # Histogram
                plt.figure()
                plt.hist(self.df[col])
                plt.title("Histogram")
                plt.savefig("histogram.png")
                plt.show()

                # Boxplot (Seaborn)
                plt.figure()
                sns.boxplot(x=self.df[col])
                plt.title("Box Plot")
                plt.savefig("boxplot.png")
                plt.show()

                print("Plots saved successfully!")
            else:
                print("Invalid column!")
        else:
            print("Load dataset first!")


# ======================================
# MENU DRIVEN PROGRAM
# ======================================

def main():
    analyzer = SalesDataAnalyzer()

    while True:
        print("\n========= DATA ANALYSIS MENU =========")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Clean Data")
        print("4. Mathematical Operations")
        print("5. Search / Sort")
        print("6. Statistical Analysis")
        print("7. Create Pivot Table")
        print("8. Visualize Data")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            path = input("Enter CSV file path: ")
            analyzer.load_data(path)

        elif choice == "2":
            analyzer.explore_data()

        elif choice == "3":
            analyzer.clean_data()

        elif choice == "4":
            analyzer.mathematical_operations()

        elif choice == "5":
            analyzer.search_sort_filter()

        elif choice == "6":
            analyzer.statistical_analysis()

        elif choice == "7":
            analyzer.create_pivot_table()

        elif choice == "8":
            analyzer.visualize_data()

        elif choice == "9":
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()