## Description
In this project, I set out to understand how advertising spend influences sales and to build a machine learning model that can predict sales from a given advertising budget. I worked with the Advertising dataset, which contains 200 records showing how much was spent on TV, Radio and Newspaper advertising and the sales that resulted from each.

I began by loading the data into Python with pandas and examining its structure, data types and summary statistics. I then checked it for missing values and duplicate rows. The dataset turned out to be clean, so I did not need to remove any records, and I saved a cleaned copy as a separate CSV file. To understand the data better, I created a histogram of sales, scatter plots of each advertising channel against sales, and a correlation heatmap. These visualizations showed me early on that TV advertising had the strongest relationship with sales, Radio had a moderate relationship, and Newspaper had a weak one.

Next, I divided the data into a training set and a test set so that I could evaluate the models on information they had not seen during training. I built and compared two regression models: Linear Regression, which is simple and easy to interpret, and Random Forest, which is more flexible and can capture more complex patterns. I measured their performance using R2, mean absolute error and root mean squared error. Random Forest gave the stronger results, with an R2 of approximately 0.98 and an average error of about 0.63 sales units, compared with an R2 of approximately 0.90 for Linear Regression.

To find out how advertising changes sales, I examined the Linear Regression coefficients and the Random Forest feature importance. Radio produced the largest increase in sales for each additional unit spent, TV showed the strongest overall relationship with sales, and Newspaper contributed almost nothing. Based on this, I concluded that a business would get better results by moving budget away from Newspaper advertising and towards Radio and TV.

I also kept the limitations of my work in mind. The dataset is small and has no date field, so I treated the task as a regression problem rather than a true time series forecast, and the findings describe relationships within the data without proving cause and effect.

## Files
- `sales_prediction.ipynb`: notebook with the code, charts, results and conclusions
- `Advertising.csv`: original dataset
- `cleaned_data.csv`: cleaned dataset
- `README.md`: project description

## How to Run
1. Install the libraries: `pip install -r requirements.txt`
2. Open `sales_prediction.ipynb` in VS Code or Jupyter
3. Click **Run All**

## Tools Used
Python, pandas, NumPy, scikit-learn, seaborn, matplotlib
