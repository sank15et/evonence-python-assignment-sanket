def get_early_stopping_config():
    return {
        "monitor": "val_loss",
        "patience": 3,
        "restore_best_weights": True
    }

if __name__ == "__main__":
    config = get_early_stopping_config()
    print("EarlyStopping config generated:")
    print(config)
 