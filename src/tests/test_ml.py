import unittest
from src.ml.model import MLModel

class TestMLModel(unittest.TestCase):

    def setUp(self):
        self.model = MLModel()
        self.model.load_model('path/to/model')  # Adjust the path as necessary

    def test_prediction(self):
        test_data = [[30, 1]]  # Example input data
        prediction = self.model.predict(test_data)
        self.assertIsNotNone(prediction)

    def test_evaluation(self):
        test_data = [[30, 1]]  # Example input data
        test_labels = [1]  # Example labels
        evaluation_result = self.model.evaluate(test_data, test_labels)
        self.assertGreaterEqual(evaluation_result['accuracy'], 0.8)  # Expecting at least 80% accuracy

if __name__ == '__main__':
    unittest.main()