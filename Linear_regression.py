# Linear regression project

# import libraries or packages you need
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
rng = np.random.default_rng(42)

"""
# Linear Regression from scratch
X = np.array([
    [50,  1, 20, 10],
    [60,  2, 15,  8],
    [70,  2, 10,  7],
    [80,  3, 12,  6],
    [90,  3,  8,  5],
    [100, 3,  5,  4],
    [110, 4,  7,  4],
    [120, 4,  5,  3],
    [130, 4,  3,  3],
    [140, 5,  4,  2],
    [150, 5,  2,  2],
    [160, 5,  1,  1]
])

y = np.array([
    120,
    145,
    165,
    185,
    215,
    240,
    265,
    290,
    320,
    350,
    380,
    420
])

# create random weights
weights = np.random.rand(X.shape[1]+1)
# print(weights, weights.shape)

# normalization
X = (X - X.mean(axis=0)) / X.std(axis=0)

# add bias term
X = np.column_stack((np.ones(len(X)).reshape(-1, 1), X))

learning_rate = 0.01
size = len(X)
losses = []


for i in range(1000):
    predications = X @ weights

    loss = np.mean((predications - y)**2)
    losses.append(loss)

    gradians = (2 * X.T @ (predications - y)) / size
    weights -= learning_rate * gradians

    if i % 100 == 0:
        print(loss)

print(weights)

plt.plot(losses)
plt.show()
"""

"""
# project number one
dataset = pd.read_csv("student_performance_session2.csv")
# print(dataset.shape, dataset.head(), dataset.info(), dataset.describe(), dataset.tail())

target = dataset[["FinalScore"]]
# print(target)

feature = dataset[["StudyHours"]]
# print(feature)

X_train, X_test, y_train, y_test = train_test_split(feature, target, test_size = 0.2, random_state = 42)
# print(X_train)

# plt.scatter(feature, target, color = "red")
# plt.show()

model = LinearRegression()
model.fit(X_train, y_train)
# print(model.coef_)
# print(model.intercept_)
plt.plot(X_train,model.coef_ * X_train + model.intercept_)
plt.scatter(feature, target, color = "red")
plt.show()
"""

# project number two
"""
n = 100
roast_time = np.random.uniform(8, 18, n)
weight_loss = 2.0 + 0.9 * roast_time + np.random.normal(0, 1.5, n)


plt.scatter(roast_time, weight_loss)
plt.show()


linear_model = LinearRegression()
linear_model.fit(roast_time.reshape(-1, 1), weight_loss)


print(linear_model.coef_)
print(linear_model.intercept_)
plt.scatter(roast_time, weight_loss)
plt.plot(roast_time, linear_model.predict(roast_time.reshape(-1, 1)), label = "Linear Regression")
plt.legend()
plt.show()
"""

# Project number Three
"""
number_of_samples= 80
x = np.linspace(0, 20, number_of_samples).reshape(-1, 1)
y = 7*x - 10 + np.random.normal(0, 8, number_of_samples).reshape(-1, 1)

a_linear_model = LinearRegression()
a_linear_model.fit(x, y)
# print(a_linear_model.coef_)
# print(a_linear_model.intercept_)
# print(a_linear_model.predict([[3.25]]))

plt.scatter(x, y)
plt.plot(x, a_linear_model.predict(x), label = "Linear Regression")
plt.legend()
plt.show()
"""

# Project number four
"""
a_dataset = pd.read_csv("diabetes_prediction_dataset1.csv")
X_diabetes = a_dataset[["blood_glucose_level", "age"]]
y_diabetes = a_dataset[["bmi"]]
# print(X_diabetes.iloc[:, 1])

another_linear_model = LinearRegression()
another_linear_model.fit(X_diabetes, y_diabetes)
# print(y_diabetes.shape, X_diabetes.shape)

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
ax.scatter(X_diabetes.iloc[:, 1], X_diabetes.iloc[:, 0], y_diabetes['bmi'], label = "Diabetes")
plt.show()

# print(r2_score(y_diabetes, another_linear_model.predict(X_diabetes)))
"""

# Project number five
"""
from sklearn.datasets import fetch_california_housing
housing = fetch_california_housing(as_frame = True)
housing_df = housing.frame

x_df = housing_df[["MedInc"]]
y_df = housing_df["MedHouseVal"]

x_df_train, x_df_test, y_df_train, y_df_test = train_test_split(
    x_df, y_df, test_size = 0.3
)

house_model = LinearRegression()
house_model.fit(x_df_train, y_df_train)
a_r2 = r2_score(y_df_test, house_model.predict(x_df_test))

# print(a_r2)

x_df_1 = housing_df[["MedInc", "HouseAge", "AveRooms"]]
y_df_1 = housing_df["MedHouseVal"]

x_df_1_train, x_df_1_test, y_df_1_train, y_df_1_test = train_test_split(
    x_df_1, y_df_1, test_size = 0.3
)

house_model_1 = LinearRegression()
house_model_1.fit(x_df_1_train, y_df_1_train)
# print(house_model_1.score(x_df_1_test, y_df_1_test))
"""

# Project number six
"""
house_data = pd.DataFrame({
"Area": [ 60,65,70,75,80,85,90,95,100,105,110,115,120,125,
130,135,140,145,150,155,160,165,170,175,180,185, 190,195,200,205,210,215,220,225,230,235,240,245,
250,255,260,265,270,275,280,285,290,295 ],
"Bedrooms": [ 1,1,2,2,2,2,2,3,3,3,3,3,3,3, 4,4,4,4,4,4,4,4,4,5,5,5, 5,5,5,5,5,5,6,6,6,6,6,6, 6,6,7,7,7,7,7,7,7,7 ],
"Age": [ 30,28,26,24,22,20,18,17,16,15,14,13,12,11, 10,9,8,8,7,7,6,6,5,5,4,4, 3,3,2,2,2,1,1,1,1,1,1,1,
1,1,1,1,1,1,1,1,1,1 ],
"Price": [ 130,145,158,170,185,198,210,228,245,258,270,285,300,315,
328,340,355,365,375,392,400,410,425,438,450,462, 475,488,500,515,528,540,555,568,580,595,610,625,
640,652,665,680,695,708,720,735,750,765 ]
})

house_data = house_data.sample(frac = 1, random_state = 42).reset_index(drop = True)
X_house_data = house_data.drop(columns = ["Price"])
y_house_data = house_data["Price"]
# print(X_house_data, y_house_data)
# print(house_data)

x_dataset_tr, x_dataset_te, y_dataset_tr, y_dataset_te = train_test_split(
    X_house_data, y_house_data, test_size = 0.2, random_state = 42
)

linear_regression_model = LinearRegression()
linear_regression_model.fit(x_dataset_tr, y_dataset_tr)
predicted_price = linear_regression_model.predict(x_dataset_te)
# print(predicted_price, y_dataset_te)

compare_matrix = np.array(predicted_price)
compare_matrix = np.vstack((compare_matrix, y_dataset_te)).T

# print(compare_matrix)

a_point = pd.DataFrame(
    [[140, 4, 5]],
    columns = ["Area", "Bedrooms", "Age"]
)

a_prediction = linear_regression_model.predict(a_point)
# print(a_prediction)
idx = np.argsort(y_dataset_te)

a_mae = mean_absolute_error(compare_matrix[1], compare_matrix[0])
a_mse = mean_squared_error(compare_matrix[1], compare_matrix[0])
a_r2_1 = r2_score(compare_matrix[1], compare_matrix[0])

# print(a_mae)
# print(a_mse)
# print(a_r2_1)

y_dataset_te = np.array(y_dataset_te)[idx]

plt.plot(y_dataset_te)
plt.plot(predicted_price[idx])
plt.show()
"""

# Project number seven
"""
# create the original function with noises
x = np.linspace(-3,3,100)
y = np.sin(4*x) + x + rng.uniform(size= len(x))

# in sklearn library you have to give data in two dimensional
x = x.reshape((len(x),1))

# create train and test data split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size = 0.2, random_state = 1)

# create regressor
regressor = LinearRegression()
regressor.fit(x_train, y_train)

# with these lines of code you can see the weights and bias
# print(regressor.coef_)
# print(regressor.intercept_)

new_x_train = np.concatenate((x_train, np.sin(4*x_train)), axis = 1)
new_x_test = np.concatenate((x_test, np.sin(4*x_test)), axis = 1)

regressor.fit(new_x_train, y_train)
print(regressor.score(new_x_test, y_test))
"""

# Project number Eight
"""
from Learning_Python_For_AI import linear_model

quiz_data = pd.DataFrame({
"study_hours":
[4.8,11.4,8.9,7.4,2.3,2.3,1.2,10.5,7.4,8.6,0.7,11.7,10.1,2.9,2.6,2.6,4.0,6.5,5.5,3.8,7.5,2.1,3.9,4.7,5.7,9.5,2.8,6.4,
7.3,1.0,7.5,2.5,1.2,11.4,11.6,9.8,4.0,1.6,8.4,5.6,1.9,6.2,0.9,11.0,3.5,8.1,4.1,6.5,6.8,2.6,11.7,9.4,11.3,10.8,7.4,
11.1,1.5,2.8,1.0,4.2],
"videos_watched":
[15,12,17,14,20,23,24,12,8,14,12,0,24,6,8,23,0,11,7,23,10,18,16,7,2,2,0,4,9,6,8,6,8,7,11,1,0,15,22,22,23,4,2,
11,7,21,2,0,2,4,14,13,2,0,4,22,13,6,8,14],
"practice_solved":
[14,25,12,31,38,31,3,29,36,22,38,14,28,35,12,31,6,21,27,1,5,27,27,19,29,10,27,24,38,32,0,26,12,2,38,5,7,26
,8,36,32,23,14,31,31,23,11,38,1,2,36,16,1,1,27,22,36,31,32,0],
"quiz_score":
[59.7,94.2,82.2,83.1,72.2,62.8,43.3,97.3,78.1,88.6,61.2,86.6,97.9,59.2,43.3,72.4,48.4,74.1,66.6,54.6,67.3,55.2,
68.7,54.5,67.1,69.7,47.2,62.9,81.4,50.7,64.3,53.8,44.5,88.3,100.0,67.1,36.4,59.6,85.4,80.9,68.6,69.8,35.0,100
,60.6,82.2,50.8,77.4,55.7,32.3,100.0,77.8,76.1,74.3,74.4,100.0,55.3,56.6,44.6,47.0]
})

X = quiz_data.drop("quiz_score", axis=1)
y = quiz_data['quiz_score']

x_train, x_test, y_train, y_test = train_test_split(X, y, test_size= 0.2, random_state= 42)

linear_regression = LinearRegression()
linear_regression.fit(x_train, y_train)
MSE = mean_squared_error(y_test, linear_regression.predict(x_test))
MAE = mean_absolute_error(y_test, linear_regression.predict(x_test))
R2 = r2_score(y_test, linear_regression.predict(x_test))
# print("MSE:",MSE, "MAE:",MAE, "R2:",R2)


plt.plot(np.arange(len(x_test)), linear_regression.predict(x_test), 'r')
plt.plot(np.arange(len(x_test)), y_test, 'b')
plt.show()


print(linear_model.coef_)
"""