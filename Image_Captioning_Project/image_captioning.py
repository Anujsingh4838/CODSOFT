from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

# Load pre-trained BLIP model
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

# Take image name/path from user
image_path = input("Enter image path: ")

# Open image
image = Image.open(image_path).convert("RGB")

# Process image
inputs = processor(image, return_tensors="pt")

# Generate caption
with torch.no_grad():
    output = model.generate(**inputs, max_new_tokens=30)

# Decode caption
caption = processor.decode(output[0], skip_special_tokens=True)

print("\nGenerated Caption:")
print(caption)