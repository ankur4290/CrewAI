import unittest
from test_social_media_manager import TestPlatforms

suite = unittest.TestLoader().loadTestsFromTestCase(TestPlatforms)
print('Suite count:', suite.countTestCases())
for test in suite:
    print('Test:', test)
