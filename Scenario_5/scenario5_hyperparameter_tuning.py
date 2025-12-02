from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.ensemble import RandomForestClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
grid = GridSearchCV(
    model,
    {"max_depth": [3,5,7], "n_estimators": [50,100]},
    cv=3
)

grid.fit(X_train, y_train)

print("Best Params:", grid.best_params_)
