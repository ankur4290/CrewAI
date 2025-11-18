import unittest
import sys
from io import StringIO

# Capture output
old_stdout = sys.stdout
sys.stdout = captured_output = StringIO()

loader = unittest.TestLoader()
suite = loader.discover('.', pattern='test_social_media_manager.py')
runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
result = runner.run(suite)

# Restore stdout
sys.stdout = old_stdout

print('CAPTURED OUTPUT:')
print(captured_output.getvalue())
print(f'Summary: Tests run: {result.testsRun}, Failures: {len(result.failures)}, Errors: {len(result.errors)}')
