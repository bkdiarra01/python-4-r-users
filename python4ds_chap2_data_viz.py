#Import packages
from lets_plot import * # noqa: F403, F401
from palmerpenguins import load_penguins
import pandas as pd
from skimpy import clean_columns
import glob
import numpy as np
import toml
from rich import print_json

LetsPlot.setup_html()

#Loading data
penguins = load_penguins()
penguins

#Afficher les premières lignes
penguins.head()

(
    ggplot(penguins, aes(x="flipper_length_mm", y="body_mass_g"))
    + geom_point(aes(color="species"))
    + geom_smooth(method="lm")
)


#Visualizing distributions
(
    ggplot(penguins, aes(x = 'species'))
    + geom_bar()
)

url = "https://raw.githubusercontent.com/byuidatascience/data4python4ds/master/data-raw/flights/flights.csv"
flights = pd.read_csv(url)

flights.head()
flights.info()#Afficher les info sur les variables

#Covertir une variable en date-time
flights['time_hour']
flights['time_hour'] = pd.to_datetime(flights['time_hour'], format="%Y-%m-%dT%H:%M:%SZ")

#Manipulating rows in Data frames


df = pd.DataFrame(
    data = np.reshape(range(36), (6, 6)),
    index = ["a", "b", "c", "d", "e", "f"],
    columns=["col" + str(i) for i in range(6)],
    dtype= float,
)
df["col6"] = ["apple", "orange", "pineapple", "mango", "kiwi", "lemon"]
df

#Accessing rows
df.loc[["a", "b"]]  #Using index
df.iloc[0] #Using position

df.iloc[[0, 2]]

#Filtering rows using query
df.query("col6 == 'kiwi' or col6 == 'pineapple'")

df.query("col0 > 6")

flights.query("month == 1 and day == 1")

#Re-arranging rows
flights.sort_values(['year', 'month', 'day', 'dep_time'])

#using ascending = F
flights.sort_values('dep_delay', ascending=False)

(
    flights.query("dep_delay <= 10 and dep_delay >= -10")
    .sort_values('arr_delay', ascending = False)
    .iloc[[0, 1, 2]]
)

#Creating new column
df['newcolumn0'] = 5 #Adding a column with constant value
df

df['newcolumn0'] = [0, 1, 2, 3, 4, 5]
df
#Add new variables from existing ones
(
    flights.assign(
        gain = lambda row: row['dep_delay'] - row['arr_delay'],
        speed = lambda row: row['distance'] / row['air_time']*60,
    )
)

#Selecting columns
df['col0'] #One column
df[['col0', 'newcolumn0', 'col2']] #multiple columns
df.iloc[:, [0, 1]] #columns using position

#Selecting particulars rows and columns
df.loc[['a', 'b'], ['col0', 'newcolumn0', 'col2']]

#using data types
flights.select_dtypes('int') #int types variables

#Selecting columns using patterns
df.loc[:, df.columns.str.startswith('new')]
#we cas use others functions like endswiths, contains etc.

#Rename variables
df.rename(columns={"col3": "letters", "col4": "names", "col6": "fruit"})
df.columns = df.columns.str.capitalize()
df.columns.str.replace('Col', 'Original_column') #replacing specific parts of column names

#Arrange columns
df = pd.DataFrame(
    data=np.reshape(range(36), (6, 6)),
    index=["a", "b", "c", "d", "e", "f"],
    columns=["col" + str(i) for i in range(6)],
    dtype=float,
)
df

df[['col5', 'col3', 'col1', 'col4', 'col2', 'col0']]
df.reindex(sorted(df.columns), axis=1)

#Grouping and aggregating
flights.groupby('month')[['dep_delay']].mean()
flights.groupby('month')[['dep_delay']].agg("mean")

(
    flights.groupby('month').agg(
        mean_delay = ('dep_delay', "mean"),
        count_flights = ('dep_delay', "count"),
    )
)

#Group by multiples columns
month_year_delay = flights.groupby(['month', 'year']).agg(
        mean_delay = ('dep_delay', "mean"),
        count_flights = ('dep_delay', "count"),
    )

month_year_delay
#Using reset_index to manage the index
month_year_delay.reset_index()
month_year_delay.reset_index(1)#to only change the year index to a column

#Grouping and transforming
flights['max_delay_month'] = flights.groupby('month')['arr_delay'].transform("max")
flights['delay_frac_of_max'] = flights['arr_delay'] / flights['max_delay_month']
flights[
    ["year", "month", "day", "arr_delay", "max_delay_month", "delay_frac_of_max"]
].head()

#Tidy data
df = pd.DataFrame(
    {
        "first": ["John", "Mary"],
        "last": ["Doe", "Bo"],
        "job": ["Nurse", "Economist"],
        "height": [5.5, 6.0],
        "weight": [130, 150],
    }
)
print("unmelted df")
df
print("Melted df")
df.melt(id_vars= ['first', 'last'], value_vars= ['height', 'weight'], var_name= 'quantity')
#Using job as id_vars
df.melt(id_vars= 'job', value_vars= ['height', 'weight'], var_name= 'quantity')

#Wide to long meltin
df = pd.DataFrame(
    {
        "A1970": {0: "a", 1: "b", 2: "c"},
        "A1980": {0: "d", 1: "e", 2: "f"},
        "B1970": {0: 2.5, 1: 1.2, 2: 0.7},
        "B1980": {0: 3.2, 1: 1.3, 2: 0.1},
        "X": dict(zip(range(3), np.random.randn(3))),
        "id": dict(zip(range(3), range(3))),
    }
)
df
pd.wide_to_long(df, stubnames= ['A', 'B'], i = 'id', j = 'year')

#Pivoting
data = {
    "value": np.random.randn(20),
    "variable": ["A"] * 10 + ["B"] * 10,
    "date": (
        list(pd.date_range("1/1/2000", periods=10, freq="ME"))
        + list(pd.date_range("1/1/2000", periods=10, freq="ME"))
    ),
}
df = pd.DataFrame(data, columns=["date", "variable", "value"])
df.sample(5)
df.pivot(columns= 'variable', index= 'date', values= 'value')

#Importing data files
students = pd.read_csv("data/students.csv")
students

#Cleaning columns names

students = clean_columns(students)

#Change the type of variables
students['favourite_food'] = students['favourite_food'].astype('string')
students['age'] = students['age'].replace('five', 5)
students['meal_plan'] = students['meal_plan'].astype('category')
students.info()

#Changing multiple variables types
students = students.astype({"student_id": "int", "full_name": "string", "age": "int"})
students.info()

#Import a list of files
list_of_df = [
    pd.read_csv(x)
    for x in ["data/01-sales.csv", "data/02-sales.csv", "data/03-sales.csv"]
]
sales_files = pd.concat(list_of_df)
sales_files

#using glob to import based on pattern

list_of_csvs = glob.glob("data/*-sales.csv")
print(list_of_csvs, "\n")
sales_files = pd.concat([pd.read_csv(x) for x in list_of_csvs])

#Exporting
students.to_csv('data/students-clean.csv')

#Exporting in feather format which preserve data information
students.to_feather("data/students-clean.feather")

print_json(data=toml.load("pyproject.toml"))
