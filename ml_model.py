import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression

df=pd.read_csv("house_price_dataset_clean.csv")

X=df[['Size (sq. ft.)','Bedrooms','Bathrooms','Age of House (Years)','Distance to City Center (Miles)']]

y=df['Price']

lr_model=LinearRegression()
lr_model.fit(X,y)

pickle.dump(lr_model,open("lr_model.pkl","wb"))
print("Trained lr_model dumped into a .pkle file")