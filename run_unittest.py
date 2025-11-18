import unittest
from test_social_media_manager import TestPlatforms

suite = unittest.TestLoader().loadTestsFromTestCase(TestPlatforms)
runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)
print('Tests run:', result.testsRun)
print('Failures:', len(result.failures))
print('Errors:', len(result.errors))
