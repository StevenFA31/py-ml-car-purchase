import pandas as pd
from sklearn import tree
import joblib
import graphviz


df = pd.read_csv('./data/car_data.csv')

# Note : Convertir 'Gender' en numérique (Male=1, Female=0)
df['Gender'] = df['Gender'].map({'Male': 1, 'Female': 0})

x = df.drop(columns=['User ID', 'Purchased'])
y = df['Purchased']

model = tree.DecisionTreeClassifier()
model.fit(x, y)

joblib.dump(model, 'car-purchase-decision.joblib')

tree.export_graphviz(
    model,
    out_file='car-purchase-decision.dot',
    feature_names=['age', 'gender', 'AnnualSalary'],
    class_names=['Not Purchased', 'Purchased'],
    label='all',
    filled=True
)

dot_path = 'car-purchase-decision.dot'

graph = graphviz.Source.from_file(dot_path)
graph.render(format='png')
