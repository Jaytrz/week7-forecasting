Jayden Trzpuc

1.2

The 30-day plot shows a repeating weekly pattern in order volume. Some days have higher orders, while other days have lower orders. The yearly plot hides this pattern because the overall upward trend makes the smaller weekly changes harder to see.

1.3

We hold back the last 65 days to test how well the model predicts data it has never seen before. This helps us understand how accurately the model would predict future orders in a real business. If we tested on all 365 days, the model would already have seen the data, making the results less reliable.

2.

MAE RESULTS
-------------------------
Average MAE: 28.59
Naive MAE: 14.25
Seasonal Naive MAE: 8.99

The seasonal naive gave the best results with an MAE of 8.99. Its strength is that it considers the order volume on the same weekday from the previous week. With the periodicity in the data being one week, this approach is capable of detecting such changes. The average approach gives the same result all the time, whereas the naive approach is based on the previous day’s volume.

3.
LR MAE RESULTS
-------------------------
Linear Regression MAE: 14.58

ALL MODEL RESULTS
-------------------------
Average: 28.59
Naive: 14.25
Seasonal Naive: 8.99
Linear Regression: 14.58

My linear regression model scored an MAE of 14.58, while the naive method scored 14.25. The regression model performed slightly worse than the naive method.

The regression model uses a straight line to understand the overall upward trend in order volume over time. However, it cannot recognize the repeating weekly pattern where orders go up and down on different days.

Looking at the 30-day graph, we can see that order volume changes throughout each week. The regression model cannot see these weekly changes because it only uses the day number to make predictions.

The seasonal naive method performed better because it uses the same weekday from the previous week. This shows that having the right information is important when making accurate predictions.

4.

WR MAE RESULTS
-------------------------
Weekday Regression MAE: 6.59

My model learned most of the predictable patterns in the data, including the upward trend and weekly order patterns. There is very little room left for improvement because the remaining errors are mostly caused by random noise. Since random noise cannot be predicted, even a more advanced model would have difficulty improving the results.