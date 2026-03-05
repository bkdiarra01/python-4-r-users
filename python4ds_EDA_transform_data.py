#Loading packages
import pandas as pd
from lets_plot import *
from lets_plot.mapping import as_discrete
from pandas.api.types import CategoricalDtype
from skimpy import skim

LetsPlot.setup_html()

#Import datasets
diamonds = pd.read_csv(
    "https://github.com/mwaskom/seaborn-data/raw/master/diamonds.csv")

#Rendre certaines catégories ordinales
diamonds['cut'] = diamonds['cut'].astype(
    CategoricalDtype(categories= ["Fair", "Good", "Very Good", "Premium", "Ideal"],
    ordered= True)
    )

diamonds['color'] = diamonds['color'].astype(
    CategoricalDtype(
        categories= ["D", "E", "F", "G", "H", "I", "J"], ordered = True
    )
)

#Afficher une partie des données
diamonds.head()

#Creating smaller_diamonds which haven't no connection to the original one
smaller_diamonds = diamonds.query("carat < 3").copy()

(
    ggplot(smaller_diamonds, aes(x = 'carat')) 
    + geom_histogram(binwidth = 0.01)
)

#Unsual value
unsual = diamonds.query("y < 3 or y > 20").loc[:, ['x', 'y', 'z', 'price']]
unsual

#Drop the entire row with the strange values
condition = ((diamonds['y'] < 3) | (diamonds['y'] > 20))
diamonds2 = diamonds.loc[~ condition, :]

# replacing the unusual values with missing values
diamonds2 = diamonds.copy()
condition = ((diamonds2['y'] < 3) | (diamonds2['y'] > 20))
diamonds2.loc[condition, 'y'] = pd.NA

(ggplot(diamonds2, aes(x="x", y="y")) + geom_point())

#pandas built-in tools for EDA
diamonds2.describe()
sum_table = diamonds2.describe().round(1)
sum_table

#Transpose the summary table
sum_table = sum_table.T
sum_table

#Customize table
(
    diamonds2.groupby(['cut', 'color'])['price']
    .mean()
    .unstack()
    .apply(lambda x: x / 1e3)
    .fillna("-")
    .style.format(precision = 2)
    .set_caption("Sale price (thousands)")
)

#Crosstabulation
pd.crosstab(diamonds2['color'], diamonds2['cut']).style.background_gradient(cmap = 'plasma')

pd.crosstab(diamonds2['color'], diamonds2['cut']).style.background_gradient(cmap = 'plasma', axis=1)

pd.crosstab(diamonds2['color'], diamonds2['cut']).style.background_gradient(cmap = 'plasma', axis = 0)
#Using bar in tables
(
    pd.crosstab(diamonds2['color'], diamonds2['cut'])
    .style.format(precision= 0)
    .bar(color = "#d65f5f")
)

pd.crosstab(diamonds["color"], diamonds["cut"]).style.highlight_max().format("{:.0f}")

#Graphics using pandas
diamonds2.value_counts('cut').sort_index().plot.bar(title = "Counts", rot = 0);

diamonds2['price'].plot.hist(bins=100, title = "Price");

