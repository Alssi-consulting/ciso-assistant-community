from types import SimpleNamespace
from uuid import uuid4


def test_closed_event_payload_carries_subject(monkeypatch):
    from core.views import emit_quick_form_event

    captured = {}
    monkeypatch.setattr(
        "automation.workflows.events.dispatch_named_event",
        lambda event_key, payload, folder_id: captured.update(
            event_key=event_key, payload=payload, folder_id=folder_id
        ),
    )
    subject_id = uuid4()
    response = SimpleNamespace(
        id=uuid4(),
        ref_id="QF-1",
        name="Qualification",
        quick_form_id=uuid4(),
        quick_form=SimpleNamespace(ref_id="SUP", urn="urn:test:qf:sup"),
        publication_id=None,
        status="closed",
        resolution="accepted",
        outcome_refs="",
        computed_values={},
        score=None,
        submitted_by_id=None,
        decided_by_id=None,
        folder_id=uuid4(),
        subject_content_type_id=1,
        subject_content_type=SimpleNamespace(model="entity"),
        subject_object_id=subject_id,
    )
    emit_quick_form_event(response, "closed")

    assert captured["event_key"] == "quickformresponse.closed"
    assert captured["payload"]["subject_model"] == "entity"
    assert captured["payload"]["subject_object_id"] == str(subject_id)
