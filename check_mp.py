import mediapipe as mp

print("MediaPipe Location:")
print(mp.__file__)

print("\nAvailable Attributes:")
print(dir(mp))

print(hasattr(mp, "solutions"))