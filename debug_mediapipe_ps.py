import sys
import traceback
import pkgutil
import os

print('Python executable:', sys.executable)
print('Python version:', sys.version)

try:
    import mediapipe as mp
    print('mediapipe version:', getattr(mp, '__version__', None))
    print('mediapipe file:', getattr(mp, '__file__', None))
    try:
        print('\nmediapipe top-level modules:')
        print([name for _, name, _ in pkgutil.iter_modules(mp.__path__)])
    except Exception as e:
        print('Could not list mediapipe submodules:', e)
except Exception:
    print('Failed to import mediapipe:')
    traceback.print_exc()

print('\n--- Attempt import mediapipe.tasks.python ---')
try:
    import importlib
    m = importlib.import_module('mediapipe.tasks.python')
    print('Imported mediapipe.tasks.python, submodules:')
    print([name for _, name, _ in pkgutil.iter_modules(m.__path__)])
    try:
        mv = importlib.import_module('mediapipe.tasks.python.vision')
        print('vision submodules:', [name for _, name, _ in pkgutil.iter_modules(mv.__path__)])
    except Exception as e:
        print('Could not import mediapipe.tasks.python.vision:', e)
except Exception:
    print('Failed to import mediapipe.tasks.python:')
    traceback.print_exc()

print('\n--- List site-packages/mediapipe files (first 200 entries) ---')
site = os.path.join(os.path.dirname(sys.executable), '..', 'Lib', 'site-packages')
site = os.path.normpath(site)
mpath = os.path.join(site, 'mediapipe')
print('Computed site-packages path:', site)
print('Computed mediapipe path:', mpath)
if os.path.isdir(mpath):
    count = 0
    for root, dirs, files in os.walk(mpath):
        for f in files:
            print(os.path.join(root, f))
            count += 1
            if count >= 200:
                break
        if count >= 200:
            break
else:
    print('mediapipe directory not found at computed path')

print('\n--- Check model file presence in project models directory ---')
proj_models = os.path.join(os.path.dirname(__file__), 'models')
print('project models dir:', proj_models)
if os.path.isdir(proj_models):
    print(os.listdir(proj_models))
else:
    print('models directory missing')

