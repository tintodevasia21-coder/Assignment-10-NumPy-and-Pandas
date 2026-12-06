import numpy as np

temperatures_w1 = np.array([22.5, 25.3, 20.8, 23.4, 26.1, 24.8, 21.9])

print("Week 1 Temperatures:")
print(temperatures_w1)
print("Shape:", temperatures_w1.shape)
print("Data Type:", temperatures_w1.dtype)
print("Number of Elements:", temperatures_w1.size)
fahrenheit = (temperatures_w1 * 9/5) + 32

print("Temperature in Fahrenheit:")
print(fahrenheit)
print("Maximum Temperature:", np.max(temperatures_w1))
print("Minimum Temperature:", np.min(temperatures_w1))
print("Mean Temperature:", np.mean(temperatures_w1))
# First three days
print("First Three Days:", temperatures_w1[:3])

# Weekend (last two days)
print("Weekend Temperatures:", temperatures_w1[-2:])

# Middle three days
print("Middle Three Days:", temperatures_w1[2:5])
temperatures = np.array([
    [22.5, 25.3, 20.8, 23.4, 26.1, 24.8, 21.9],
    [19.2, 22.5, 21.3, 24.0, 23.5, 22.8, 20.1]
])

print("Two Weeks Temperature Data:")
print(temperatures)
print("Shape:", temperatures.shape)
print("Data Type:", temperatures.dtype)
print("Total Elements:", temperatures.size)

# Week 1
print("Week 1:", temperatures[0])

# Week 2
print("Week 2:", temperatures[1])

# Weekend temperatures for both weeks
print("Weekend Temperatures:")
print(temperatures[:, -2:])
import pandas as pd

marks = pd.Series(
    [95, 92, 89, 85, 80],
    index=['Rank1', 'Rank2', 'Rank3', 'Rank4', 'Rank5']
)

print("Student Marks:")
print(marks)
print("First Rank Mark:", marks.iloc[0])
print("Top 3 Ranks:")
print(marks.loc[['Rank1', 'Rank2', 'Rank3']])
print("Third Rank Mark:", marks.iloc[2])
print("Marks Greater Than 90:")
print(marks[marks > 90])
marks.loc['Rank1'] = 100

print("Updated Marks:")
print(marks)
marks = marks.drop('Rank5')

print("After Removing Last Rank:")
print(marks)
cgpa = marks / 10

print("CGPA:")
print(cgpa)
import pandas as pd

data = {
    'TransactionID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],

    'ProductCategory': [
        'Electronics', 'Clothing', 'Electronics', 'Furniture',
        'Clothing', 'Electronics', 'Furniture', 'Clothing',
        'Furniture', 'Electronics'
    ],

    'Region': [
        'North', 'South', 'North', 'East', 'West',
        'North', 'East', 'West', 'South', 'North'
    ],

    'Amount': [200, 150, 300, 450, 200, 250, 300, 180, 350, 400]
}

transactions = pd.DataFrame(data)

print(transactions)
print("First 5 Rows:")
print(transactions.head())
print("Last 5 Rows:")
print(transactions.tail())
print("Shape:", transactions.shape)
print("Column Names:")
print(transactions.columns)
print("Data Types:")
print(transactions.dtypes)
print(transactions[['ProductCategory', 'Amount']])
print(transactions.iloc[:, -3:])
filtered_data = transactions[
    (transactions['Region'] == 'North') &
    (transactions['Amount'] > 200)
]

print(filtered_data)
print(transactions['ProductCategory'].value_counts())
print("Unique Regions:")
print(transactions['Region'].unique())
region_mean = transactions.groupby('Region')['Amount'].mean()

print("Average Amount by Region:")
print(region_mean)
region_mean = transactions.groupby('Region')['Amount'].mean()

print("Average Amount by Region:")
print(region_mean)
transactions.loc[
    transactions['TransactionID'] == 102, 'Amount'
] = 165

print(transactions)
transactions['Discount'] = transactions['Amount'] * 0.10

print(transactions)
transactions = transactions[
    transactions['TransactionID'] != 109
]

print(transactions)
transactions = transactions.drop(columns=['Discount'])

print(transactions)

