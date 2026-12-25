from src.data_loader import load_data

train, test, test_label = load_data()

print("Train shape:", train.shape)
print("Test shape:", test.shape)
print("Test label shape:", test_label.shape)

print("\nFirst 5 training samples:")
print(train[:5])

print("\nFirst 5 test labels:")
print(test_label[:5])
