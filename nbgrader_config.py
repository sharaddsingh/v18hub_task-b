import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # nbgrader injects get_config when it loads this file. Import it only
    # for the type checker so that injection is left in place at runtime.
    from traitlets.config.application import get_config

c = get_config()

c.CourseDirectory.course_id = "python_basics_101"
c.CourseDirectory.root = os.path.dirname(os.path.abspath(__file__))
c.ExecutePreprocessor.timeout = 60
c.ExecutePreprocessor.interrupt_on_timeout = True
