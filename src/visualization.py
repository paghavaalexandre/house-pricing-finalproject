import matplotlib.pyplot as plt
import seaborn as sns

def houseprice_histogram_plot(df):
    plt.figure(figsize=(12, 4))
    plt.hist(df['median_house_value'], bins=50)
    plt.xlabel('median_house_value')
    plt.ylabel('values')
    plt.title('Median House Value')
    plt.show()
def income_vs_price_plot(df):
    plt.figure(figsize=(10, 6))
    sns.regplot(x='median_income', y='median_house_value', data=df, line_kws={'color': 'r'})
    plt.xlabel('median income')
    plt.ylabel('median house value')
    plt.title('median income vs median house value')
    plt.show()
def oceanproximity_vs_price_boxplot(df):
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='ocean_proximity', y='median_house_value', data=df, hue='ocean_proximity',
                palette=['darkblue', 'yellow', 'green', 'red', 'violet'])
    plt.xlabel('ocean_proximity')
    plt.ylabel('median house value')
    plt.title('ocean proximity vs median house value')
    plt.show()
def ocean_count_countplot(df):
    plt.figure(figsize=(10, 6))
    sns.countplot(x='ocean_proximity', data=df)
    plt.title("house count by ocean proximity")
    plt.show()
def population_price_scatterplot(df):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='population_of_hosueholds', y='median_house_value', data=df)
    plt.xscale('log')
    plt.xlabel('population_of_households (log)')
    plt.ylabel('median house_value')
    plt.title('population per household vs house value')
    plt.show()
def rooms_price_scatterplot(df):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='rooms_per_household', y='median_house_value', data=df)
    plt.xscale('log')
    plt.xlabel('rooms_per_household(log)')
    plt.ylabel('median house_value')
    plt.title('rooms per household vs house value')
    plt.show()
def correlation_heatmap(df):
    plt.figure(figsize=(10, 6))
    sns.heatmap(df.corr(numeric_only=True), annot=True)
    plt.title("Correlation Heatmap")
    plt.show()

