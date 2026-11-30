# character normalization 
Arabic and Persian characters  are different characters. 
Used replace() 
the old version failed the test, but the fixed version passed.
# virtual environment 
It was not clear whether Python was running inside a virtual environment.
Used `sys.prefix` and `sys.base_prefix`
# lesson: REPL vs Script
A REPL runs Python commands interactively, one at a time. A script is a `.py` file that contains code and runs as a whole.i used a Python script for testing because it makes the code easier to save, run again, and debug.