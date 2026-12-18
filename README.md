

\# Handwritten Digit Recognition using CNN



\## Project Overview

This project uses a Convolutional Neural Network (CNN) to recognize handwritten digits from 0 to 9 using the MNIST dataset.



\## Dataset

\- Total Images: 70,000

\- Training Images: 60,000

\- Testing Images: 10,000

\- Image Size: 28 × 28

\- Classes: 10 (0–9)



\## CNN Architecture

1\. Conv2D (32 filters, 3×3, ReLU)

2\. MaxPooling2D (2×2)

3\. Flatten

4\. Dense (64 neurons, ReLU)

5\. Dense (10 neurons, Softmax)



\## Model Configuration

\- Optimizer: Adam

\- Loss: Sparse Categorical Crossentropy

\- Epochs: 5

\- Batch Size: 64



\## Results

\- Training Accuracy: 99.24%

\- Validation Accuracy: 98.47%

\- Test Accuracy: 98.12%

\- Test Loss: 0.0571



\## Technologies Used

\- Python

\- TensorFlow / Keras

\- NumPy

\- Pandas

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- Streamlit

\- Pillow



\## Run the Application



Install dependencies:



pip install -r requirements.txt



Run:



streamlit run app/app.py



\## Model

Trained model: models/cnn\_digit\_model.keras



\## Author

Mahak Suthar



