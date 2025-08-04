import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


train_data = pd.read_csv('train_new.csv')

X = train_data[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']]
y = train_data['Survived']

X['Sex'] = X['Sex'].map({'female': 0, 'male': 1})

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

test_data = pd.read_csv('files/test.csv')
X_test = test_data[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']]
X_test['Sex'] = X_test['Sex'].map({'female': 0, 'male': 1})

test_predictions = rf.predict(X_test)
output = pd.DataFrame({
    'PassengerId': test_data['PassengerId'],
    'Survived': test_predictions
})
output.to_csv('output.csv', index=False)

y_pred_val = rf.predict(X_test)  
print("Accuracy:", accuracy_score(y_test, y_pred_val))

