import datetime
import enum
from typing import Any, Self

from pydantic import BaseModel


class BusinessError(ValueError):
    def __init__(self, resCode: int, resMsg: str) -> None:
        self.resCode = resCode
        self.resMsg = resMsg


class BaseResponse(BaseModel):
    resCode: int
    resMsg: str

    @classmethod
    def model_validate_json(
        cls,
        json_data: str | bytes | bytearray,
        *,
        strict: bool | None = None,
        context: Any | None = None,
        by_alias: bool | None = None,
        by_name: bool | None = None,
    ) -> Self:
        response = BaseResponse.model_validate_json(json_data)
        if response.resCode != 10000:
            raise BusinessError(
                resCode=response.resCode,
                resMsg=response.resMsg,
            )

        return super().model_validate_json(
            json_data,
            strict=strict,
            context=context,
            by_alias=by_alias,
            by_name=by_name,
        )


class LineTypeEnum(enum.IntEnum):
    DOWN = 1
    UP = 2
    CIRCLE = 3

    def __str__(self) -> str:
        match self:
            case LineTypeEnum.DOWN:
                return "下行"
            case LineTypeEnum.UP:
                return "上行"
            case LineTypeEnum.CIRCLE:
                return "环线"


class LatLng(BaseModel):
    longitude: float
    latitude: float


type LatLngOptional = LatLng | None


class LineListRequest(BaseModel):
    Line_Id: int | None = None
    Line_Type: LineTypeEnum | None = None
    Line_Name: str | None = None
    Station_Id: int | None = None
    Station_Name: str | None = None


class LineListItem(BaseModel):
    Line_Id: int
    Line_Type: LineTypeEnum
    Line_Name: str
    Start_Time: datetime.time
    End_Time: datetime.time
    Ticket: int
    Mile: int
    Start_Station_Name: str
    End_Station_Name: str
    Plan_Time: str | None = None
    Station_Sort: int | None = None


class LineListResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[LineListItem]


class ListByLineRequest(BaseModel):
    Line_Id: int | None = None
    Line_Type: LineTypeEnum | None = None


class ListByLineItem(BaseModel):
    Line_Id: str
    Line_Type: int
    Station_Id: str
    stationCode: str
    Station_Name: str
    Sort: int
    gpsSort: int
    Distance: float
    LatLng: LatLng
    Type: int


class ListByLineResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[ListByLineItem]


class NearListRequest(BaseModel):
    Lng: float
    Lat: float
    Distance: int = 500


class NearListItem(BaseModel):
    Station_Id: str
    stationCode: str
    Station_Name: str
    LatLng: LatLng
    Distance: float


class NearListResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[NearListItem]


class StationListRequest(BaseModel):
    Station_Name: str | None = None


class StationListItem(BaseModel):
    Station_Id: str
    stationCode: str
    Station_Name: str
    LatLng: LatLng


class StationListResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[StationListItem]


class BusListRequest(BaseModel):
    Line_Id: int | None = None
    Line_Type: LineTypeEnum | None = None
    BusId: str | None = None
    BusNo: str | None = None


class BusListItem(BaseModel):
    BusId: str
    productId: int
    BusNo: str
    Oil_Type: int
    High: int
    Speed: float
    Direction: int
    Line_Id: int
    Line_Type: LineTypeEnum
    Current_Station_Sort: int
    IsArrive: int
    Run_Type: int
    GpsTime: datetime.datetime | None = None
    RecTime: datetime.datetime | None = None
    StepGps: str | None = None
    LatLng: LatLngOptional = None


class BusListResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[BusListItem]


class LineGPSRequest(BaseModel):
    Line_Id: int
    Line_Type: LineTypeEnum


class LineGPSResponse(BaseModel):
    resCode: int
    resMsg: str
    value: str


class LineGPSListItem(BaseModel):
    Type: int
    gps: str


class LineGPSListRequest(BaseModel):
    Line_Id: int
    Line_Type: LineTypeEnum


class LineGPSListResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[LineGPSListItem]


class DayPlanTimeItem(BaseModel):
    BusId: str
    Plan_Time: datetime.datetime
    driverName: str
    Run_Type: int
    Start_Station_Name: str
    startStationType: int
    End_Station_Name: str


class DayPlanTimeRequest(BaseModel):
    Line_Id: int
    Line_Type: LineTypeEnum


class DayPlanTimeResponse(BaseModel):
    resCode: int
    resMsg: str
    value: list[DayPlanTimeItem]
