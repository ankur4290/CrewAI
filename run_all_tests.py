import unittest

loader = unittest.TestLoader()
suite = loader.discover('.', pattern='test_social_media_manager.py')
runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)
print('Total tests run:', result.testsRun)
print('Failures:', len(result.failures))
print('Errors:', len(result.errors))
