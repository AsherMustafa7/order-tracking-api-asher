import os
import requests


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
    
    def request(self, methord:str,url:str,**kwargs):
        kwargs.setdefault("timeout",self.timeout)
        return self.session.request(method=methord,url=url,**kwargs)
    