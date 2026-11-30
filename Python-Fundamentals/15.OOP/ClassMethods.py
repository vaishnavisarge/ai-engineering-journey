# A class method operates on the class itself rather than an individual object.

#Program: A registry that tracks the number of AI models created and allows you to create a model through
# an alternative constructor.

class AIModel:
    model_count = 0

    def __init__(self, name, accuracy):
        self.name = name
        self.accuracy = accuracy
        AIModel.model_count += 1

    @classmethod
    def total_models(cls):
        return cls.model_count

    @classmethod
    def create_from_string(cls, data):
        name, accuracy = data.split(",")
        return cls(name, float(accuracy))


model1 = AIModel("Spam Detector", 94.5)
model2 = AIModel("Fraud Detector", 97.2)

model3 = AIModel.create_from_string("Recommendation Engine,91.8")

print(model3.name)
print(model3.accuracy)
print("Total models:", AIModel.total_models())

# How it works
# - model_count is a class variable shared by all instances.
# - @classmethod transforms a method into a class method.
# - cls refers to the class itself, not an individual object.
# - total_models() reads the shared class variable.
# - create_from_string() is an alternative constructor that creates an object from a comma-separated string.

# using a class method, we can also create an object from a string:
# model = AIModel.create_from_string("Spam Detector,94.5")