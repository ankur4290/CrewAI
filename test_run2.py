import unittest
import test_social_media_manager

suite = unittest.TestLoader().loadTestsFromModule(test_social_media_manager)
print('Tests found:', suite.countTestCases())
if suite.countTestCases() > 0:
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    print('Run:', result.testsRun, 'Fail:', len(result.failures), 'Err:', len(result.errors))
else:
    print('No tests found')
