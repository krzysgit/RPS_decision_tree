from feature_extractors import extract_features
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

window_length = 8
features = {
    'list_of_digits': [0,1],
    'last_subsequence_n': [8,4,2],
    'last_distribution_ns': [8,4,2],
}


def string_into_windows(string, window_length):
    assert len(string)-window_length > 0
    return [[string[i:i+window_length],string[window_length+i+1]] for i in range(len(string)-window_length-1)]
def windows_into_features(windows, features):
    X, y = [],[]
    for window in windows:
        X.append(extract_features(window[0],**features))
        y.append(window[1])
    return X, y
def string_into_features(string, window_length, features):
    #convert to a list
    string = [int(string[i]) for i in range(len(string))]
    windows = string_into_windows(string, window_length)
    features = tuple(windows_into_features(windows, features))
    return features

train_string = '100101011101010111000101011100010101011110010000101011110000110011110001101010010001011100101010010111010001010010101111000011111000110011001000011110001101010001010101111010100101011001110001010101011110010010110100010101100101'
test_string = '101110011101110100000111000101010101111001010100011010111100011100101010111001111000110110011000011101001101010010010100010101110101010101110001010101111000101010000011010101'
X_train, y_train = string_into_features(train_string, window_length, features)
X_test, y_test = string_into_features(test_string, window_length, features)
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train,y_train)
y_pred = rf.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))



