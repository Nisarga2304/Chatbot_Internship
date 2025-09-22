from transformers import pipeline
from PIL import Image

# Text model
nlp_model = pipeline("text-generation", model="gpt2")

def chat_with_text(prompt):
    return nlp_model(prompt, max_length=50, num_return_sequences=1)[0]['generated_text']

def analyze_image(image_path):
    # Placeholder: in a real app you would integrate CLIP or BLIP model
    return f"Analyzed image at {image_path}, looks interesting!"
