we used two regression models in our project to predict median house values
in the california. models used were:linear regression and decision tree regression.
our objective was to create predictive models and evaluate which model performed better and
captured the relationships between variables the best. we also needed to find which features influnced house pricing strongly.

two model performances were evaluated using coefficient of determination (r2) and mean squared error (mse). mse measures 
average squared difference between predicted and actual house values. to make it clear it explaine show far models predictions are 
from actual values on average. if mse is low it means that model is making close predictions to actual values of houses.
the r^2 score measures the proportion of variance in the target variable that is explained by the model
scores closer to 1, indicating better explanatory power.

during actual evaluation we can see that linear regression had mse close to 3.83 billion and r^2 score of 0.60. on the 
other hand decision tree had mse of 4.32 billion and r^2 score of 4.32 billion. as we can conclude from this numbers
linear reggresion model makes slightly more accurate predictions and also explaines bigger proportion of variability
in house prices. from this we can conclude that linear model performed better. while initial numbers of mse seem high, 
we must remember that it is squared error so when number in dataset are high and reach big digits like 500,000 dollars, 
even slightes error will result in high mse number.

better performance of linear regression shows us that relationship between different variables and house prices are 
mostly linear. fo example throughout our study variable of median income consistently showed storng positive relationship
with house prices which we also can see from our vizualizations. as income increased house prices also followed the same
pattern making medium income the most influental factor. other variables like geographical location
(ocean_proximity) also affect housing prices, which we can also see in vizualizations, as we went more inland the prices
started to fall so houses near ocean or unique places like island were driving house prices high. from this we can
conclude that there is high desiarability of coastal properties.

other features like number of rooms also show moderate positive relationship, so as size of houses grow price also 
increases, also other features like population that we added doesnt seem to have much effect on prices, which we found
interesting. all of this suggests that economic and geographical factors are the main things that drive real estate 
prices. 


in the end decision tree model performed slightly worse, this can be explained, because decision trees are more senitive
to noise and often overfit the data when not accuartly tuned, which may be our fault and lesson to consider for the 
future. linear regression is more simple and helps generalazie study data better to correctly predict test part.


overall we learned that house prices in california are mostly driven by income and geographical factors, not population
size and house density. linear regression performed better, which tells us that sometimes
simpler models can predict values better than complex ones when relationships between dataset features are straight 
forward and linear.









