import pkgutil
import unittest

import reports


class ReportsTest(unittest.TestCase):
    def test_every_report_has_a_run_function(self):
        for module in pkgutil.iter_modules(reports.__path__, "reports."):
            self.assertTrue(callable(__import__(module.name, fromlist=["run"]).run))
