import unittest
from schema_oracle.core import diff_schemas, generate_boundary_payload, infer_schema

class TestSchemaOracle(unittest.TestCase):
    def test_infer_and_breaking_diff(self):
        v1 = infer_schema({"id": 1, "name": "alice"})
        v2 = {"type": "object", "properties": {"id": {"type": "string"}, "name": {"type": "string"}, "email": {"type": "string"}}, "required": ["id", "name"]}
        res = diff_schemas(v1, v2)
        self.assertEqual(len(res["breaking"]), 1)
        self.assertEqual(len(res["non_breaking"]), 1)
        b = generate_boundary_payload(v1)
        self.assertEqual(b, {"id": 0, "name": ""})
