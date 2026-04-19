class FeatureStore:
    def __init__(self):
        self.features = {}

    def add_feature(self, feature_name, feature_data):
        self.features[feature_name] = feature_data

    def get_feature(self, feature_name):
        return self.features.get(feature_name)

    def update_feature(self, feature_name, new_feature_data):
        if feature_name in self.features:
            self.features[feature_name] = new_feature_data
        else:
            raise ValueError("Feature not found")

    def delete_feature(self, feature_name):
        if feature_name in self.features:
            del self.features[feature_name]
        else:
            raise ValueError("Feature not found")

class Feature:
    def __init__(self, name, data):
        self.name = name
        self.data = data

    def __str__(self):
        return f"Feature '{self.name}' with data: {self.data}"

class FeatureGroup:
    def __init__(self, name):
        self.name = name
        self.features = []

    def add_feature(self, feature):
        self.features.append(feature)

    def get_features(self):
        return self.features

class FeatureStoreClient:
    def __init__(self, feature_store):
        self.feature_store = feature_store

    def get_feature(self, feature_name):
        return self.feature_store.get_feature(feature_name)

    def add_feature(self, feature_name, feature_data):
        self.feature_store.add_feature(feature_name, feature_data)

    def update_feature(self, feature_name, new_feature_data):
        self.feature_store.update_feature(feature_name, new_feature_data)

    def delete_feature(self, feature_name):
        self.feature_store.delete_feature(feature_name)

feature_store = FeatureStore()
client = FeatureStoreClient(feature_store)

feature1 = Feature("feature1", "data1")
feature2 = Feature("feature2", "data2")

feature_store.add_feature(feature1.name, feature1.data)
feature_store.add_feature(feature2.name, feature2.data)

print(client.get_feature(feature1.name))
print(client.get_feature(feature2.name))

client.update_feature(feature1.name, "new_data1")
print(client.get_feature(feature1.name))

client.delete_feature(feature2.name)
try:
    print(client.get_feature(feature2.name))
except ValueError as e:
    print(e)

feature_group = FeatureGroup("group1")
feature_group.add_feature(feature1)
print(feature_group.get_features())