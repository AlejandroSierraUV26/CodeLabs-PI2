import os
from roboflow import Roboflow

api_key = os.environ.get("ROBOFLOW_API_KEY")
print(f"API Key encontrada: {api_key}")

rf = Roboflow(api_key=api_key)
workspace = rf.workspace("roboflow-100")
print("Workspace cargado correctamente")

project = workspace.project("hard-hat-workers")
print("Proyecto cargado correctamente")

import os
from roboflow import Roboflow

api_key = os.environ.get("ROBOFLOW_API_KEY")
print(f"API Key encontrada: {api_key}")

rf = Roboflow(api_key=api_key)
workspace = rf.workspace("roboflow-100")
print("Workspace cargado correctamente")

project = workspace.project("hard-hat-workers")
print("Proyecto cargado correctamente")

dataset = project.version(1).download("yolov9")

