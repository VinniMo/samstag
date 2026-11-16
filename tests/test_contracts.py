import unittest

from samstag.domain.contracts import (
    ContractError,
    PublicOccurrence,
    QualityDecision,
    RawEvent,
)


class RawEventContractTests(unittest.TestCase):
    def test_round_trip_preserves_extra_fields_and_is_defensive(self):
        source = {"title": "Concert", "adapter_metadata": {"page": 2}}
        event = RawEvent.from_mapping(source)

        source["adapter_metadata"]["page"] = 9
        first = event.to_dict()
        first["adapter_metadata"]["page"] = 7

        self.assertEqual(event.to_dict(), {
            "title": "Concert", "adapter_metadata": {"page": 2},
        })

    def test_rejects_non_textual_known_field(self):
        with self.assertRaisesRegex(ContractError, "title"):
            RawEvent.from_mapping({"title": ["Concert"]})

    def test_preserves_missing_fields_instead_of_inventing_defaults(self):
        self.assertEqual(RawEvent.from_mapping({"title": "Concert"}).to_dict(), {
            "title": "Concert",
        })


class QualityDecisionContractTests(unittest.TestCase):
    def test_round_trip_preserves_dictionary_boundary(self):
        value = {
            "event": {"id": "event-1", "title": "Concert"},
            "status": "approved",
            "reason": "reviewed",
            "evidence_urls": ["https://example.test/event"],
        }

        self.assertEqual(QualityDecision.from_mapping(value).to_dict(), value)

    def test_evidence_is_optional_for_assessment_decisions(self):
        decision = QualityDecision(
            event=RawEvent.from_mapping({"title": "Concert"}),
            status="review",
            reason="missing_start_time",
        )
        self.assertNotIn("evidence_urls", decision.to_dict())

    def test_rejects_unknown_status(self):
        with self.assertRaisesRegex(ContractError, "inconnu"):
            QualityDecision.from_mapping({
                "event": {}, "status": "maybe", "reason": "uncertain",
            })


class PublicOccurrenceContractTests(unittest.TestCase):
    def test_serializes_existing_public_shape(self):
        occurrence = PublicOccurrence.from_parts(
            {"id": "event-1", "title": "Concert", "custom": True},
            ["https://example.test/event"],
        )

        self.assertEqual(occurrence.to_dict(), {
            "id": "event-1",
            "title": "Concert",
            "custom": True,
            "evidence_urls": ["https://example.test/event"],
        })

    def test_requires_an_event_identifier(self):
        with self.assertRaisesRegex(ContractError, "identifiant"):
            PublicOccurrence.from_parts({"title": "Concert"}, [])


if __name__ == "__main__":
    unittest.main()
