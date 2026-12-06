# import tensorflow as tf
# import numpy as np
# from PIL import Image

# # Load the model
# model = tf.keras.models.load_model("models/lung_model.h5")

# # Load and resize the image to match model input shape
# image = Image.open("images/lung.jpg").convert('RGB')
# image = image.resize((224, 224))  # Resize to (224, 224)
# image_array = np.array(image)
# image_array = np.expand_dims(image_array, axis=0)  # Shape: (1, 224, 224, 3)

# # Predict
# prediction = model.predict(image_array)

# # Print raw prediction
# print("Raw Prediction:", prediction)

# # Interpret result
# if prediction.shape[1] == 1:
#     label = "Positive" if prediction[0][0] > 0.5 else "Negative"
# else:
#     class_index = np.argmax(prediction)
#     label = f"Predicted class index: {class_index}"

# print("Result:", label)

from tensorflow.keras.preprocessing import image
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.efficientnet import preprocess_input
from PIL import Image

# Load model
model = load_model('models/lung_model.h5')

# Class names
class_names = ['normal', 'Cancerous']

# Path to your test image (put image in the same folder or provide full path)
img_path = "images/lung.jpg"

# Load and preprocess image
img = image.load_img(img_path, target_size=(224, 224))
img_array = image.img_to_array(img)
img_array = preprocess_input(img_array)
img_array = np.expand_dims(img_array, axis=0)

# Predict
prediction = model.predict(img_array)[0][0]

# Interpret result
if prediction > 0.5:
    predicted_class = class_names[1]
    confidence = prediction * 100
else:
    predicted_class = class_names[0]
    confidence = (1 - prediction) * 100

print(f"\n✅ Predicted Class: {predicted_class} ({confidence:.2f}% confidence)")

# Show image with prediction
plt.imshow(Image.open(img_path))
plt.title(f"Prediction: {predicted_class} ({confidence:.2f}%)")
plt.axis('off')
plt.show()
