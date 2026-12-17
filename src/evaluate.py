import pandas as pd
import pickle
from sklearn.metrics import accuracy_score
import yaml
import os
from urllib.parse import urlparse
import mlflow

os.environ['MLFLOW_TRACKING_URI'] = "https://dagshub.com/md-zaid-10/ML_Pipeline.mlflow"
os.environ['MLFLOW_TRACKING_USERNAME'] = "md-zaid-10"
os.environ['MLFLOW_TRACKING_PASSWORD'] = "1fd19eac22424d36a16b8bd33331647e417ec07f"


# Load parameters from params.yaml
params = yaml.safe_load(open("params.yaml"))["train"]

def evaluate(data_path,model_path):
    data=pd.read_csv(data_path)
    X = data.drop(columns=["Outcome"])
    y = data["Outcome"]

    mlflow.set_tracking_uri("https://dagshub.com/md-zaid-10/ML_Pipeline.mlflow")

    ## load the model from the disk
    model=pickle.load(open(model_path,'rb'))

    predictions=model.predict(X)
    accuracy=accuracy_score(y,predictions)
    ## log metrics to MLFLOW

    mlflow.log_metric("accuracy",accuracy)
    print(f"Model accuracy:{accuracy}")

if __name__=="__main__":
    evaluate(params["data"],params["model"])