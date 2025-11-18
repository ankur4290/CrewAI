import sys
import os
sys.path.insert(0, os.getcwd())
import unittest
from test_social_media_manager import *

# Run tests manually
suite = unittest.TestSuite()
suite.addTest(unittest.makeSuite(TestPlatforms))
suite.addTest(unittest.makeSuite(TestCalendarGeneration))
suite.addTest(unittest.makeSuite(TestReports))
suite.addTest(unittest.makeSuite(TestAPIPosting))
suite.addTest(unittest.makeSuite(TestConfiguration))

runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)

print(f'\nSUMMARY: Tests run: {result.testsRun}, Failures: {len(result.failures)}, Errors: {len(result.errors)}')
if result.failures:
    print('FAILURES:')
    for test, traceback in result.failures:
        print(f'  {test}: {traceback}')
if result.errors:
    print('ERRORS:')
    for test, traceback in result.errors:
        print(f'  {test}: {traceback}')
