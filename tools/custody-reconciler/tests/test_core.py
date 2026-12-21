from custody_reconciler.core import Device, classify


def ship(dest_type="vendor", when="2026-03-10T12:00:00"):
    return {"destination_site": "VENDOR-A", "destination_type": dest_type, "shipped_at": when}


def san(method="purge", result="pass", verifiers=2, when="2026-03-01T12:00:00"):
    return {"method": method, "result": result, "verifier_count": str(verifiers), "timestamp": when}


def device(data_bearing="yes", sanitizations=None, shipment=None):
    return Device("SN1", "SSD", "DC-01", data_bearing, sanitizations or [], shipment)


def test_not_data_bearing_is_excluded():
    assert classify(device("no", shipment=ship())) == "NOT_DATA_BEARING"


def test_unknown_part_needs_review():
    assert classify(device("unknown")) == "NEEDS_CLASSIFICATION"


def test_shipped_without_sanitization_is_exposed():
    assert classify(device(shipment=ship())) == "EXPOSED"


def test_failed_sanitization_counts_as_none():
    assert classify(device(sanitizations=[san(result="fail")], shipment=ship())) == "EXPOSED"


def test_in_custody_without_sanitization_is_pending():
    assert classify(device()) == "PENDING"


def test_sanitized_after_shipment_is_custody_gap():
    late = san(when="2026-03-15T12:00:00")
    assert classify(device(sanitizations=[late], shipment=ship())) == "SANITIZED_AFTER_SHIPMENT"


def test_clear_only_is_too_weak_for_external_release():
    assert classify(device(sanitizations=[san(method="clear")], shipment=ship())) == "WEAK_METHOD"


def test_single_verifier_is_unverified():
    assert classify(device(sanitizations=[san(verifiers=1)], shipment=ship())) == "UNVERIFIED"


def test_purged_with_two_verifiers_before_release_is_verified():
    assert classify(device(sanitizations=[san()], shipment=ship())) == "VERIFIED"


def test_internal_transfer_allows_clear():
    assert classify(device(sanitizations=[san(method="clear")], shipment=ship("internal"))) == "VERIFIED"


def test_strongest_passing_method_wins():
    records = [san(method="clear"), san(method="destroy")]
    assert classify(device(sanitizations=records, shipment=ship())) == "VERIFIED"


def test_purge_before_shipment_counts_even_if_destroyed_later():
    records = [san(method="purge"), san(method="destroy", when="2026-03-20T12:00:00")]
    assert classify(device(sanitizations=records, shipment=ship())) == "VERIFIED"


def test_clear_before_shipment_with_purge_after_is_weak():
    records = [san(method="clear"), san(method="purge", when="2026-03-20T12:00:00")]
    assert classify(device(sanitizations=records, shipment=ship())) == "WEAK_METHOD"
