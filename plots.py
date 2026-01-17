import matplotlib.pyplot as plt

def histogram(df):
    plt.figure()
    plt.hist(df["total_bill"], bins=20)
    plt.title("Histogram rachunków")
    plt.xlabel("Rachunek")
    plt.ylabel("Ilość")
    plt.show()

def boxplot(df):
    plt.figure()
    plt.boxplot(df["total_bill"])
    plt.title("Outliery w rachunkach")
    plt.ylabel("Rachunek")
    plt.show()

def scatter_bill_tip(df):
    plt.figure()
    plt.scatter(df["total_bill"], df["tip"])
    plt.title("Rachunek a napiwek")
    plt.xlabel("Rachunek")
    plt.ylabel("Napiwek")
    plt.show()

def bar_tip_by_day(df):
    avg_tip = df.groupby("day")["tip"].mean()
    plt.figure()
    avg_tip.plot(kind="bar")
    plt.title("Średni napiwek wg dnia")
    plt.xlabel("Dzień")
    plt.ylabel("Średni napiwek")
    plt.show()

def bar_bill_by_sex(df):
    avg_bill = df.groupby("sex")["total_bill"].mean()
    plt.figure()
    avg_bill.plot(kind="bar")
    plt.title("Średni rachunek wg płci")
    plt.xlabel("Płeć")
    plt.ylabel("Średni rachunek")
    plt.show()
