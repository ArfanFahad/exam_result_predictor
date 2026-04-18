import pandas as pd
from sklearn.linear_model import LinearRegression

# loading dataset
data = pd.read_csv('../data/student_scores.csv')

# input (X) and output (y)
X = data[["study_hours"]]
y = data["exam_score"]

# create model 
model = LinearRegression()

# train model 
model.fit(X, y)

# make prediction 
predicted_score = model.predict(pd.DataFrame({'study_hours': [4]}))

print("Predicted score for 4 hours study:", predicted_score[0])