import sys
import io
import traceback
import numpy as np

class NeoLabInterpreter:
    def __init__(self):
        # The 'Workspace' - stores user variables and pre-loads math functions
        self.workspace = {
            'np': np,
            'pi': np.pi,
            'inv': np.linalg.inv,
            'eye': np.eye,
            'ones': np.ones,
            'zeros': np.zeros,
            'linspace': np.linspace,
            'sin': np.sin,
            'cos': np.cos,
            'sqrt': np.sqrt
        }

    def execute(self, command):
        """Executes string input and captures the output."""
        command = command.strip()
        if not command:
            return ""

        output_buffer = io.StringIO()
        sys.stdout = output_buffer

        try:
            try:
                result = eval(command, {"__builtins__": __builtins__}, self.workspace)
                if result is not None:
                    print(result)
            except SyntaxError:
                exec(command, {"__builtins__": __builtins__}, self.workspace)
        except Exception:
            print(traceback.format_exc().splitlines()[-1])
        finally:
            sys.stdout = sys.__stdout__

        return output_buffer.getvalue()

    def get_variables(self):
        """Returns the current workspace variables for the UI."""
        # Filter out internals and the np module itself
        return {k: v for k, v in self.workspace.items()
                if not k.startswith('_') and k not in ['np', 'pi', 'inv', 'eye', 'ones', 'zeros', 'linspace', 'sin', 'cos', 'sqrt']}
