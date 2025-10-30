from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import joblib
import os

MODEL_PATH = "digitsDedector/digitPridictModel.pkl"

try:
 if not os.path.exists(MODEL_PATH):
    print("training model")
    digits_Data = load_digits()

    x_train, x_test, y_train, y_test = train_test_split(
    digits_Data.data, digits_Data.target, test_size=0.2, random_state=42
    )

    model = LogisticRegression(max_iter=10000)
    model.fit(x_train, y_train)

    print("Model Accuracy:", model.score(x_test, y_test))
    joblib.dump(model, MODEL_PATH)
 else:
    print("existing loading model...")
    model = joblib.load(MODEL_PATH)
except Exception as e:
    print(f"error in model training")
    exit()

def pridict_num(img_path):
    try:
      img = Image.open(img_path).convert("L")
      img = img.resize((8, 8))

      img_array = np.array(img)
      img_array = 16 - (img_array / 16)

      img_array = img_array.flatten().reshape(1, -1)

      prediction = model.predict(img_array)[0]

      print(f"Predicted Digit: {prediction}")
      plt.imshow(np.array(img).reshape(8, 8), cmap="gray")
      plt.title(f"Predicted: {prediction}")
      plt.show()
    except FileNotFoundError:
        print(f"image not found: path = {img_path}")
    except Exception as e:
        print(f"error during pridicting number: {e}")


image_number_name = "seven"

pridict_num(
    rf" "# add image path inside -> " "
)
