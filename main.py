from analyzer import DataAnalyzer
from plots import histogram, boxplot, scatter_bill_tip, bar_tip_by_day, bar_bill_by_sex

an = DataAnalyzer()


an.show_info()
an.show_stats()
an.check_nulls()


df = an.clean_data()


histogram(df)
boxplot(df)
scatter_bill_tip(df)
bar_tip_by_day(df)
bar_bill_by_sex(df)


print("\nWNIOSKI:")
print("1. W danych są wartości odstające w kolumnie 'total_bill'.")
print("2. Wraz ze wzrostem rachunku rośnie napiwek.")
print("3. Średni napiwek różni się w zależności od dnia tygodnia.")
print("4. Średni rachunek różni się w zależności od płci.")
print("5. Po usunięciu braków dane są spójne.")
print("Koniec programu.")
