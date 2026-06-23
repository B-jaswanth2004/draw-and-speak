import pygame
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
import pyttsx3
from PIL import Image, ImageDraw

# Initialize Pygame and pyttsx3
pygame.init()
engine = pyttsx3.init()

# Set up the screen dimensions
width, height = 300, 300
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Draw and Speak')

# Initialize variables for drawing
drawing = False
last_pos = None

# Create a blank image for drawing
img = Image.new('L', (width, height), color=255)  # L mode for grayscale
draw = ImageDraw.Draw(img)

# Function to speak a letter
def speak_letter(letter):
    engine.say(letter)
    engine.runAndWait()

# Function to predict the drawn letter
def predict_letter(img, model, scaler):
    img_resized = img.resize((20, 20)).convert('L')  # Resize to 20x20
    img_array = np.array(img_resized).flatten()
    img_scaled = scaler.transform([img_array])  # Normalize the image data
    prediction = model.predict(img_scaled)
    return chr(prediction[0])

# Main drawing loop
def main():
    global drawing, last_pos
    model = KNeighborsClassifier(n_neighbors=3)
    scaler = StandardScaler()
    
    # Load the pre-trained model (For example purposes, assuming model is trained)
    # You need to replace this part with actual loading of a trained KNN model
    # model.fit(X_train, y_train) or load using joblib/pickle
    
    # Load a scaler, it should match the preprocessing done during model training
    # scaler = joblib.load('scaler.pkl')
    
    clock = pygame.time.Clock()
    
    while True:
        screen.fill((255, 255, 255))  # Clear the screen with white color
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                drawing = True
                last_pos = event.pos

            elif event.type == pygame.MOUSEMOTION:
                if drawing:
                    pygame.draw.line(screen, (0, 0, 0), last_pos, event.pos, 5)
                    draw.line(last_pos, event.pos, fill=0, width=5)
                    last_pos = event.pos

            elif event.type == pygame.MOUSEBUTTONUP:
                drawing = False
                letter = predict_letter(img, model, scaler)
                print(f"Predicted Letter: {letter}")
                speak_letter(letter)
                img = Image.new('L', (width, height), color=255)
                draw = ImageDraw.Draw(img)

        pygame.display.flip()
        clock.tick(60)  # Refresh at 60 frames per second

if __name__ == '__main__':
    main()
