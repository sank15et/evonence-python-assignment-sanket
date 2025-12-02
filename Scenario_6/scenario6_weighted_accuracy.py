def weighted_accuracy(y_true, y_pred):
    weights = {0:1, 1:2}
    total = 0
    correct = 0
    for a, p in zip(y_true, y_pred):
        w = weights[a]
        total += w
        if a == p:
            correct += w
    return correct / total

if __name__ == "__main__":
    print(weighted_accuracy([0,1,1,0], [0,1,0,0]))
