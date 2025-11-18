import unittest
import test_social_media_manager

loader = unittest.TestLoader()
suite = loader.loadTestsFromModule(test_social_media_manager)
print(f'Total tests loaded: {suite.countTestCases()}')
for test_group in suite:
    print(f'Test group: {test_group}, count: {test_group.countTestCases()}')
