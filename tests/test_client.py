from czx_bus_api.client import CzxBusApiClient
from czx_bus_api.models import (
    BusListRequest,
    DayPlanTimeRequest,
    LineGPSListRequest,
    LineGPSRequest,
    LineListRequest,
    LineTypeEnum,
    ListByLineRequest,
    NearListRequest,
    StationListRequest,
)

client = CzxBusApiClient()


def test_get_line_list():
    client.get_line_list(LineListRequest(Line_Id=46, Line_Type=LineTypeEnum.UP))


def test_get_list_by_line():
    client.get_list_by_line(
        ListByLineRequest(
            Line_Id=1,
            Line_Type=LineTypeEnum.DOWN,
        )
    )


def test_get_near_list():
    client.get_near_list(NearListRequest(Lng=119.935752, Lat=31.631984, Distance=500))


def test_get_station_list():
    client.get_station_list(StationListRequest(Station_Name="政府"))


def test_get_bus_list_api():
    client.get_bus_list(BusListRequest(Line_Id=46, Line_Type=LineTypeEnum.UP))


def test_get_line_gps():
    client.get_line_gps(LineGPSRequest(Line_Id=46, Line_Type=LineTypeEnum.UP))


def test_get_line_gps_list():
    client.get_line_gps_list(LineGPSListRequest(Line_Id=46, Line_Type=LineTypeEnum.UP))


def test_get_day_plan_time():
    client.get_day_plan_time(DayPlanTimeRequest(Line_Id=46, Line_Type=LineTypeEnum.UP))
