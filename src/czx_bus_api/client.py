import httpx

from .models import (
    BusListRequest,
    BusListResponse,
    DayPlanTimeRequest,
    DayPlanTimeResponse,
    LineGPSListRequest,
    LineGPSListResponse,
    LineGPSRequest,
    LineGPSResponse,
    LineListRequest,
    LineListResponse,
    ListByLineRequest,
    ListByLineResponse,
    NearListRequest,
    NearListResponse,
    StationListRequest,
    StationListResponse,
)

BASE_URL = "https://nczxserv.czsmk.com:8444"
# BASE_URL = "https://nczx.czsmk.com:8443/dgApi"


class CzxBusApiClient:
    def __init__(self, base_url: str = BASE_URL, timeout: int = 10):
        self.base_url = base_url
        self.timeout = httpx.Timeout(timeout=timeout)
        self.client = httpx.Client(base_url=self.base_url, timeout=self.timeout)

    def get_line_list(self, req: LineListRequest) -> LineListResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getLineList", params=params)
        response.raise_for_status()
        return LineListResponse.model_validate_json(response.text)

    def get_list_by_line(self, req: ListByLineRequest) -> ListByLineResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getListByLine", params=params)
        response.raise_for_status()
        return ListByLineResponse.model_validate_json(response.text)

    def get_near_list(self, req: NearListRequest) -> NearListResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getNearList", params=params)
        response.raise_for_status()
        return NearListResponse.model_validate_json(response.text)

    def get_station_list(self, req: StationListRequest) -> StationListResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getStationList", params=params)
        response.raise_for_status()
        return StationListResponse.model_validate_json(response.text)

    def get_bus_list(self, req: BusListRequest) -> BusListResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getBusList", params=params)
        response.raise_for_status()
        return BusListResponse.model_validate_json(response.text)

    def get_line_gps(self, req: LineGPSRequest) -> LineGPSResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getLineGPS", params=params)
        response.raise_for_status()
        return LineGPSResponse.model_validate_json(response.text)

    def get_line_gps_list(self, req: LineGPSListRequest) -> LineGPSListResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getLineGPSList", params=params)
        response.raise_for_status()
        return LineGPSListResponse.model_validate_json(response.text)

    def get_day_plan_time(self, req: DayPlanTimeRequest) -> DayPlanTimeResponse:
        params = req.model_dump(exclude_none=True, mode="json")
        response = self.client.get("/dgbus/xzBusLine/cz/getDayPlanTime", params=params)
        response.raise_for_status()
        return DayPlanTimeResponse.model_validate_json(response.text)
