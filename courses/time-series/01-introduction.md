# Read a time series plot and choose a baseline

[TSA index](README.md) · Chapter 1 introduction · CH1 and Quiz, pp. 8–23 · TD/TP 1

A time series is a sequence of observations ordered by time. Nearby observations can depend on each other, so retain chronological order when plotting and testing a forecast. Check the time interval, units, missing periods, and unusual observations first.

| What you see | What it suggests |
| --- | --- |
| A persistent rise or fall | Trend |
| Peaks in roughly the same month each year | Annual seasonality in monthly data |
| Rises and falls at irregular intervals | A cycle or other time-varying behavior |
| One unusually high or low value | A possible outlier or a genuine event to investigate |

Start with a time plot. For monthly observations, use month labels or a seasonal plot to compare the same months across years. A lag plot of $(Y_{t-1},Y_t)$ can reveal whether neighboring values move together.

**Two baselines.** The mean baseline predicts $\bar Y$ using the training period. The naïve baseline predicts the last observation $Y_T$ at each forecast horizon. Use the same later observations to compare baselines. The quiz notes introduce simple averages and the use of recent observations for forecasting.

**TD/TP 1 workflow.** Plot Los Angeles rainfall and the chemical-process color series. Simulate 48 independent values from the Normal, chi-square, and Student t distributions. The simulations can look different even when every draw is independent. Use the Dubuque monthly temperature example to practice reading seasonality.
