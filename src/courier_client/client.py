import os
import requests
from datetime import date
from dataclasses import asdict
from courier_client.models import Shipment, ShipmentRequest, Tracking
from courier_client.errors import ShipmentNotFound
class FastShipClient:

    DEFAULT_BASE_URL = "https://api.fastship.example/v1"
    def __init__(
        self,
        base_url: str,
        token: str |None = None,
        timeout: tuple[float, float] = (3.05, 10)
    ) -> None:

        # Store configuration
        self.base_url = base_url
    
        self.timeout = timeout
        if token is None:
            token = os.getenv("FASTSHIP_TOKEN")
        if not token:
            raise ValueError("FASTSHIP_TOKEN is not configured")

        self.token = token

        # Create and configure the HTTP session
        self.session = requests.Session()

        self.session.headers.update({
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/json",
            "User-Agent": "courier-client/0.1.0"
        })

    @classmethod
    def from_env(cls) -> "FastShipClient":
        return cls(
            base_url=cls.DEFAULT_BASE_URL
        )
    
    def get_safe_headers(self)->dict[str,str]:
        return {
            "Authorization": f"Bearer ************",
            "Accept": self.session.headers["Accept"],
            "User-Agent": self.session.headers["User-Agent"]
        }
    
    def requestfuncWeMade(self, methord:str,url:str,**kwargs):
        kwargs.setdefault("timeout",self.timeout)
        return self.session.request(method=methord,url=url,**kwargs)


    def parse_shipment(self,response: requests.Response) -> Shipment:
        response_data = response.json()
        return Shipment(
            awb=response_data["awb"],
            eta=date.fromisoformat(response_data["eta"]),
            status=response_data["status"],
            tokenhereinshipment=response.headers["tokenhereinshipment"]
        )

    
    def create_shipment(self, shipment_request: ShipmentRequest,idempotency_key:str) -> Shipment:

        shipment_data = asdict(shipment_request)
        shipment_data["cod_amount"] = str(shipment_data["cod_amount"])
        tokenhereinshipment=self.token
        request_headers = {
            "Idempotency-Key": idempotency_key,
            "tokenhereinshipment": tokenhereinshipment
        }

        response1 = self.requestfuncWeMade(
            "POST",
            f"{self.base_url}/shipments1",
            json=shipment_data,
            headers=request_headers,
        )
        response2 = self.requestfuncWeMade(
            "POST",
            f"{self.base_url}/shipments2",
            json=shipment_data,
            headers=request_headers,
        )

        

        print(f"Response type: {type(response1)}")
        
        print("Response json: heyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy/n: ", response1.json())
        print("Response Headers: heyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy/n: ", response1.headers)
        # printing the tokenhereinshipment token from the response
        print("Token from response:", response1.headers["tokenhereinshipment"])
    
        print(f"Response2 type: {type(response2)}")
        print("Response2 json: heyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy/n: ", response2.json())
        print("Response2 Headers: heyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy/n: ", response2.headers)
        # printing the tokenhereinshipment token from the response2
        print("Token from response2:", response2.headers["tokenhereinshipment"])

        
        return self.parse_shipment(response1)
        # --------------------------------TRACKING M04 CODE --------------------------------

    def parse_tracking(self,response: requests.Response) -> Tracking:
        response_data = response.json()
        events = response_data["events"]
        latest_event=events[-1]

        return Tracking(
            awb=response_data["awb"],
            status=response_data["status"],
            last_event=f"{latest_event['note']} at {latest_event['location']}"
            )
    def track(self,awb:str)->Tracking:
        response = self.requestfuncWeMade("GET", f"{self.base_url}/shipments/{awb}")
        if response.status_code == 404:
            raise ShipmentNotFound("Shipment not found")
        response.raise_for_status()
        print(f"Response type: {type(response)}")
        print("Response Headers: heyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy/n: ", response.json())
        print("Response Headers: heyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy/n: ", response.headers)
        # printing the tokenhereinshipment token from the response
        return self.parse_tracking(response)
       

        


        
