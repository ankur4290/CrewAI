import unittest
import test_social_media_manager

suite = unittest.TestLoader().loadTestsFromModule(test_social_media_manager)
print('Tests found:', suite.countTestCases())
print('Suite type:', type(suite))
print('Suite _tests len:', len(suite._tests))

for i, test in enumerate(suite._tests):
    print(f'Test {i}: {test}, type: {type(test)}')
    if hasattr(test, '_tests'):
        print(f'  _tests len: {len(test._tests)}')
        for j, subtest in enumerate(test._tests):
            print(f'    Subtest {j}: {subtest}, type: {type(subtest)}')
            if hasattr(subtest, 'testMethod'):
                print(f'      testMethod name: {subtest.testMethod.__name__}')
