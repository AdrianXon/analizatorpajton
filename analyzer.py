import seaborn as sns

class DataAnalyzer:
    def __init__(self):
        print("Wczytuję dane...")
        self.df = sns.load_dataset("tips")

    def show_info(self):
        print("\nInformacje o danych:")
        print(self.df.info())

    def show_stats(self):
        print("\nStatystyki liczbowo:")
        print(self.df.describe())

    def check_nulls(self):
        print("\nBraki danych:")
        print(self.df.isnull().sum())

    def clean_data(self):
        print("\nCzyszczenie braków danych...")
        self.df = self.df.dropna()
        print("Liczba wierszy po czyszczeniu:", len(self.df))
        return self.df
