import google.generativeai as genai

genai.configure(api_key='AIzaSyBKM0GHxMHnmx-Hc2ivf260WQbcYcbEWUE')

for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(model.name)