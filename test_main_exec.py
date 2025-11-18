from main import run_social_media_manager
print('Testing main function...')
try:
    result = run_social_media_manager()
    print('Main function executed successfully. Result type:', type(result))
    print('Result preview:', str(result)[:200] + '...' if len(str(result)) > 200 else str(result))
except Exception as e:
    print('Error in main function:', str(e))
    import traceback
    traceback.print_exc()
