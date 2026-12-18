
from datetime import date
from decimal import Decimal
import json
import responses

from courier_client.client import FastShipClient
from courier_client.models import ShipmentRequest


@responses.activate
def test_create_shipment():

    def shipment1_callback(request):
        tokenhereinshipment = request.headers["tokenhereinshipment"]
        return (
            201,
            {"tokenhereinshipment": tokenhereinshipment},
            json.dumps({
                "awb": "FS123456789",
                "status": "CREATED",
                "eta": "2026-11-26"
            })
        )
    def shipment1_callback2(request):
            tokenhereinshipment = request.headers["tokenhereinshipment"]
            return (
                201,
                {"tokenhereinshipment": tokenhereinshipment},
                json.dumps({
                    "awb": "Asher",
                    "status": "CREATED",
                    "eta": "2026-11-26"
                })
            )
    def shipment1_callback1_track(request):
        tokenhereinshipment = request.headers["tokenhereinshipment"]
        return (
            200,
            {"tokenhereinshipment": tokenhereinshipment},
            json.dumps({
                "awb": "FS123456789",
                "status": "IN_TRANSIT",
                "events": [
                    {
                        "ts": "2026-11-22T09:30:00Z",
                        "location": "Chennai Hub",
                        "note": "Picked up"
                    },
                    {
                        "ts": "2026-11-22T18:10:00Z",
                        "location": "Bengaluru Hub",
                        "note": "Arrived"
                    }
                ]
            })
        )
    # Arrange
    responses.add_callback(
        responses.POST,
        "https://api.fastship.example/v1/shipments1",
        callback=shipment1_callback,
        content_type="application/json"
    )
    responses.add_callback(
            responses.POST,
            "https://api.fastship.example/v1/shipments2",
            callback=shipment1_callback2,
            content_type="application/json"
        )
    
    client = FastShipClient(
        base_url="https://api.fastship.example/v1",
        token="Navya_is_sick"
    )

    shipment_request = ShipmentRequest(
        order_id="ORD-1001",
        consignee="Asha",
        phone="9876543210",
        pincode="600001",
        weight_g=750,
        cod_amount=Decimal("499.00")
    )

    # Act
    shipment = client.create_shipment(
        shipment_request,
        idempotency_key="ORD-1001-v1"
    )

    
    # Assert
    assert shipment.awb == "FS123456789"
    assert shipment.status == "CREATED"
    assert shipment.eta == date(2026, 11, 26)
    assert shipment.tokenhereinshipment == "Navya_is_sick"

@responses.activate
def test_track_shipment():

    def shipment1_callback1_track(request):
        return (
            200,
            {},
            json.dumps({
                "awb": "FS123456789",
                "status": "IN_TRANSIT",
                "events": [
                    {
                        "ts": "2026-11-22T09:30:00Z",
                        "location": "Chennai Hub",
                        "note": "Picked up"
                    },
                    {
                        "ts": "2026-11-22T18:10:00Z",
                        "location": "Bengaluru Hub",
                        "note": "Arrived"
                    }
                ]
            })
        )

    responses.add_callback(
        responses.GET,
        "https://api.fastship.example/v1/shipments/FS123456789",
        callback=shipment1_callback1_track,
        content_type="application/json"
    )

    client = FastShipClient(
        base_url="https://api.fastship.example/v1",
        token="Navya_is_sick"
    )

    tracking = client.track("FS123456789")

    assert tracking.awb == "FS123456789"
    assert tracking.status == "IN_TRANSIT"
    assert tracking.last_event == "Arrived at Bengaluru Hub"
