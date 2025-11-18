import unittest
import test_social_media_manager

suite = unittest.TestLoader().loadTestsFromModule(test_social_media_manager)
print('Tests loaded:', suite.countTestCases())
runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)
print('Tests run:', result.testsRun)
print('Failures:', len(result.failures))
print('Errors:', len(result.errors))
