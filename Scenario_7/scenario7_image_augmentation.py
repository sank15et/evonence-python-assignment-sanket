def get_augmentation_pipeline():
    pipeline = {
        "rotation_range": 20,
        "horizontal_flip": True,
        "zoom_range": 0.2
    }
    return pipeline

if __name__ == "__main__":
    print("Image Augmentation Settings:")
    print(get_augmentation_pipeline())
