import polars as pl
import os
import seaborn.objects as so
customer_data = pl.read_csv(os.path.join('data', 'customer_data.csv'))

#Afficher le shape
customer_data.shape

#Afficher les colums
customer_data.columns

#Accès aux variables et filtrage des données
customer_data.filter(pl.col('gender') == 'Female', pl.col('income') > 70000)


#slicing : les index commencent par un sur python
customer_data.slice(0, 5) #start index and the slice length

#Sorting
customer_data.sort(pl.col('birth_year'), descending=True)

#select variables
customer_data.select(pl.col(['region', 'review_text']))

#Create new variables
customer_data.with_columns(income = pl.col('income') / 1000)

#joining files
store_transactions = pl.read_csv(os.path.join('data', 'store_transactions.csv'))

customer_data.join(store_transactions, on = 'customer_id', how= 'left')

#Consecutive lines of code
(customer_data
.join(store_transactions, on = 'customer_id', how = 'left')
.filter(pl.col('region') == 'West', pl.col('feb_2005') == pl.col('feb_2005').max())
.with_columns(age = 2024 - pl.col('birth_year'))
.select(pl.col(['age', 'feb_2005']))
.sort(pl.col('age'), descending= True)
.slice(0, 1)
)

#Summarize
## Discrete data
(customer_data
.group_by(pl.col(['region', 'college_degree']))
.agg(n = pl.len())
)

## Continuous data
(customer_data
.select(pl.col(['income', 'credit']))
.mean()
)

#Combining them
(customer_data
.group_by(pl.col(['gender', 'region']))
.agg(n = pl.len(),
avg_income = pl.col('income').mean(),
avg_credit = pl.col('credit').mean()
)
.sort(pl.col('avg_income'), descending=True)
)

#visualisation
region_count = (customer_data
.group_by(pl.col('region'))
.agg(n = pl.len())
)

(so.Plot(region_count, x = 'region', y = 'n')
.add(so.Bar())
)

#Using stat function instead of calculating otherwise
(so.Plot(customer_data, x = 'region')
.add(so.Bar(), so.Hist())
)

#using dodge
region_count = (customer_data
.group_by(pl.col(['region', 'college_degree']))
.agg(n = pl.len())
)

(so.Plot(region_count, x = 'region', y = 'n', color='college_degree')
.add(so.Bar(), so.Agg(), so.Dodge())
)


#Histogram
(so.Plot(customer_data, x = 'income', color = 'region')
.add(so.Bars(), so.Hist())
)

#Scatter plot
(so.Plot(customer_data, x = 'income', y = 'credit')
.add(so.Dot())
)

(so.Plot(customer_data, x = 'star_rating', y = 'income')
.add(so.Dot(pointsize = 10, alpha = 0.5), so.Jitter(.75))
)

(so.Plot(customer_data, x = 'review_time', y = 'star_rating')
.add(so.Line())
)

#Enchainer les opérations et produire un graphique
rating_data = (customer_data
.drop_nulls(pl.col('star_rating'))
.select(pl.col(['review_time', 'star_rating']))
.with_columns(
    pl.col('review_time').str.to_date(format='%m %d, %Y').alias('review_time')
    )
.with_columns(pl.col('review_time').dt.year().alias('review_year'))
.group_by(pl.col('review_year'))
.agg(pl.mean('star_rating').alias('avg_star_rating'))
)

(so.Plot(rating_data, x = 'review_year', y = 'avg_star_rating')
.add(so.Line())
)

#Density plot
(so.Plot(customer_data, x = 'income', color = 'gender')
.add(so.Area(), so.Hist())
)

#Facet
region_count = (customer_data
.group_by(pl.col(['region', 'college_degree', 'gender']))
.agg(n = pl.len())
)

(so.Plot(region_count, x = 'region', y = 'n')
.facet('gender')
.add(so.Bar(), so.Agg(), so.Dodge())
)

