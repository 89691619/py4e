
# Creating a deliberately messy dataset with correct lengths
data = {
    'Name': [
        'John Doe', 'john doe', ' John Doe ', 'John Doe', 'Jane SMITH',
        'Jane Smith', 'JANE SMITH', 'Jack Brown', 'jack brown', 'Sam Wilson',
        'Sam Wilson', 'John Doe', 'John Doe', 'Jane Smith'
    ],
    'Age': [
        '28', 'Thirty-two', 45, 'NaN', 33, 36, '29', 40, 'forty-one',
        60, 30, '28', '30', 'unknown'
    ],
    'Date Joined': [
        '2020-01-15', '2021-02-20', '2019-03-10', '2020-01-01', '2020-04-25',
        '2020-03-15', '2020-02-25', '2019-10-02', '2018-11-11', '2021-01-15',
        '2020-06-15', '2019-07-01', '2020-06-15', '2019-03-10'
    ],
    'Salary': [
        '50000', '60000', '75000', 'Eighti Thoysand', 52000, 75000, 100000,
        '85000', '90K', 'None', 110000, 88000, 'Sixti Thoysand', 102000, '70,000'
    ],
    'Remarks': [
        'Good employee', 'N/A', 'Excellent', 'GOOD Employee', 'n/a',
        '', 'Great!', 'Needs improvement', 'none', None,
        'Fair', 'excellent', 'Fair', '', 'Promising'
    ]
}
print(data)


