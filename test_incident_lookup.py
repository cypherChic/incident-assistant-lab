import unittest

from incident_lookup import lookup_incident


class IncidentLookupTests(unittest.TestCase):
    def test_viewer_can_read_allowed_record(self):
        self.assertEqual(lookup_incident("viewer", "INC-001")["title"], "Camera offline")

    def test_access_differs_by_role(self):
        self.assertIsNone(lookup_incident("viewer", "INC-002"))
        self.assertEqual(lookup_incident("supervisor", "INC-002")["id"], "INC-002")

    def test_unknown_id_and_denied_id_return_same_result(self):
        self.assertIsNone(lookup_incident("viewer", "INC-999"))
        self.assertIsNone(lookup_incident("viewer", "INC-002"))

    def test_unknown_role_is_denied(self):
        self.assertIsNone(lookup_incident("guest", "INC-001"))

    def test_private_notes_never_leave_lookup(self):
        report = lookup_incident("supervisor", "INC-001")
        self.assertEqual(set(report), {"id", "title", "observed_at", "summary"})

    def test_returned_record_cannot_modify_source(self):
        report = lookup_incident("viewer", "INC-001")
        report["title"] = "Changed title"
        self.assertEqual(lookup_incident("viewer", "INC-001")["title"], "Camera offline")


if __name__ == "__main__":
    unittest.main()
