import torch
from model import MyModel

def load_trained_model(model_path="model.pt"):
    model = MyModel(input_features=2, output_features=3)  # adjust if needed
    model.load_state_dict(torch.load(model_path, map_location="cpu"))
    model.eval()
    return model