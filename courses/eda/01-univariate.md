# Variable types and univariate analysis

[EDA index](README.md) · Lecture I, pp. 12–33 · TP1

EDA begins by checking what a variable represents. A column with numbers can still be categorical. For example, a Titanic passenger class code represents an ordered category, while age is a measurement.

| Variable | Example | Useful summary | Plot |
| --- | --- | --- | --- |
| Nominal category | Embarkation port | Counts, proportions, mode | Bar chart |
| Ordinal category | Passenger class | Ordered counts and proportions | Ordered bar chart |
| Discrete quantity | Number of siblings aboard | Center, spread, range | Count or histogram plot |
| Continuous quantity | Age, life expectancy | Mean, median, quartiles, SD | Histogram, boxplot, or KDE |

The interquartile range is $IQR=Q_3-Q_1$. For a conventional boxplot, the whiskers reach the most extreme observed points inside the $1.5\,IQR$ fences. Points beyond the fences deserve a closer look. On skewed data, describe the median, the IQR, and the tail before relying on the mean alone. Check units, missing counts, and sample size.

**TP1 example.** Filter Gapminder to one year, run `.describe()`, find the countries at the extremes, then compare distributions or trends across years. For GDP per capita, a large right tail can make the mean noticeably higher than the median. Read the axis before interpreting a log-scale chart.

**How to explain a plot.** Name the variable and units, state center and spread, and describe asymmetry or unusual points with values read from the figure.
