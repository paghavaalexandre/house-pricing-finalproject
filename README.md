CALIFORNIA HOUSE PRICING PROJECT

team members:Alexandre Paghava, Ioanle Liparteliani

REASON BEHING THE PROJECT:
housing prices and understanding of it, is important for many people.
both individuals and big companies who work in real-estate, investment and in recreational
activities or urban planning, need to understand the housing market very well and 
what affects the prices. accurate pricing models will help them make informed decisions, and will
assist developers to understand and find growth areas. our project uses California housing dataset (built into sklearn), 
to build predictive models and discover how different variables, such as income, location and many more affect house
prices.

PROBLEM STATEMENT AND OBJECTIVES

the main objective in our project was to understand and predict 
"median house prices" in california using our dataset and different machine learning models.
our objectives included: 1. data exploration and cleaning, we reviwed our dataset, to
understand it and found what problems needed fixing and cleaning to prepare it for further work. we plotted
graphs for better understanding and added usefull collumns. 2.
model development: we implemented two types of models first linear reggression to find linear relationships between
other variables and our target variable median house prices. second model was decision tree regressor
which helped in capturing non linear patterns and more complex relationships. 3. we evaluated 
both models to understand which performed better using mean squared error and r2_score, and vizualaized predicted vs actual
house prices. 4. and our last objective was to identify which variables affected house prices the most.

DATASET DESCRIPTION AND SOURCE

Dataset: California Housing Dataset  
Source:sklearn.datasets.fetch_california_housing (original CSV also available) 
rows:20,640 (after preprocessing)
columns(features):longitude, latitude – Geographic coordinates
    - housing_median_age – Age of the house
    - total_rooms, total_bedrooms – House size metrics
    - population, households – Population density and household count
    - median_income – Median income in the block
    - ocean_proximity – Location category (encoded as numeric)
Target Variable: median_house_value – Median house price in dollars


DATA PROCESSING

the problems with processing included: cleaning the dataset, because total-bedrooms had missing values,
which needed to be filled, the total number of missing values was not that great not even 1%, so we decided to
replace nas with mean values since we would avoid loosing any information and it would not affect out work negativly.
another problem was finding and removing the outliers, extreme outliers like houses
with value more than 500,000$ (which were few), where removed to avoid skewing of the model.
while processing the dataset we also needed to encode some variables: ocean_proximity was
converted to categorical type, and encoded numerically for machine learning usage.
we also decided to add few new collumns in our dataset that we thought would be important
for house pricing, and would provide better information and understanding of what drives house prices up.
such collumns where rooms_per_household = total_rooms / households and population_of_households = population / households
we thought that those categories would be a useful addition for our study.

Installation and Setup

git clone https://github.com/paghavaalexandre/house-pricing-finalproject.git
cd house-pricing-finalproject

this project was worked on by alexandre paghava and ioane liparteliani, mostly using previous homework projects, course
materials. ai tools were used seldomly if we had some questions or somthing we couldnt solve. ideas and conclusion of
models were written by us.

ss
