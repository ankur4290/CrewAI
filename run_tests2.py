import unittest
import sys

# Import the test classes
from test_social_media_manager import TestPlatforms, TestCalendarGeneration, TestReports, TestAPIPosting, TestConfiguration

# Create test suite
suite = unittest.TestSuite()

# Add test classes
suite.addTest(unittest.makeSuite(TestPlatforms))
suite.addTest(unittest.makeSuite(TestCalendarGeneration))
suite.addTest(unittest.makeSuite(TestReports))
suite.addTest(unittest.makeSuite(TestAPIPosting))
suite.addTest(unittest.makeSuite(TestConfiguration))

# Run tests
runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)

print(f'\nSUMMARY: Tests run: {result.testsRun}, Failures: {len(result.failures)}, Errors: {len(result.errors)}')
