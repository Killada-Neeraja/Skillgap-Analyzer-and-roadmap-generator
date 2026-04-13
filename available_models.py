from google import genai

# Initialize client
client = genai.Client(api_key="AIzaSyC78V-dV2E9yTUqgvviEyG2Yjxs04zTK-o")

# List available models
models = client.models.list()

for model in models:
    print("Model Name:", model.name)
    print("-" * 50)