import time
from typing import Literal

from pydantic import BaseModel

from czx_bus_api.client import CzxBusApiClient
from czx_bus_api.models import (
    BusListItem,
    BusListRequest,
    LineListItem,
    LineListRequest,
    LineTypeEnum,
    ListByLineItem,
    ListByLineRequest,
)
from czx_bus_api.utils import haversine_distance

client = CzxBusApiClient()


class RealTimeBusStationItem(BaseModel):
    type: Literal["station"] = "station"
    station: ListByLineItem
    bus: list[BusListItem]


class RealTimeBusSpaceItem(BaseModel):
    type: Literal["space"] = "space"
    sort: int
    distance: float
    bus: list[BusListItem]


class RealTimeBus(BaseModel):
    items: list[RealTimeBusStationItem | RealTimeBusSpaceItem]
    bus_list: list[BusListItem]
    bus_line: LineListItem
    at_sort: int

    def clear_bus_list(self):
        self.bus_list.clear()
        for item in self.items:
            item.bus.clear()

    def set_bus_list(self, bus_list: list[BusListItem]):
        self.clear_bus_list()
        self.bus_list = bus_list
        for bus in bus_list:
            if bus.IsArrive:
                index = 2 * (bus.Current_Station_Sort - 1)
            else:
                index = 2 * (bus.Current_Station_Sort - 1) + 1

            assert 0 <= index < len(self.items)
            self.items[index].bus.append(bus)

    def cacl_time(self):
        bus_list = [i for i in self.bus_list if self.at_sort > i.Current_Station_Sort]
        for bus in bus_list:
            stop_count = len(
                [
                    s
                    for s in [i for i in self.items if i.type == "station"]
                    if bus.Current_Station_Sort < s.station.Sort <= self.at_sort
                ]
            )
            drive_distance = sum(
                [
                    s.distance
                    for s in [i for i in self.items if i.type == "space"]
                    if bus.Current_Station_Sort <= s.sort <= self.at_sort
                ]
            )
            if bus.IsArrive == 0 and bus.LatLng:
                drive_leave_station = next(
                    s
                    for s in [i for i in self.items if i.type == "station"]
                    if s.station.Sort == bus.Current_Station_Sort
                )
                drive_leave_distance = haversine_distance(
                    drive_leave_station.station.LatLng.longitude,
                    drive_leave_station.station.LatLng.latitude,
                    bus.LatLng.longitude,
                    bus.LatLng.latitude,
                )
                drive_distance -= drive_leave_distance

            drive_time = drive_distance / 500
            stop_time = stop_count * 0.5
            totle_time = drive_time + stop_time
            yield bus, stop_count, totle_time

    @classmethod
    def new(
        cls,
        bus_line: LineListItem,
        station_list: list[ListByLineItem],
        at_station: ListByLineItem,
    ):
        items: list[RealTimeBusStationItem | RealTimeBusSpaceItem] = []

        for index, station in enumerate(station_list):
            is_last = index == len(station_list) - 1
            items.append(
                RealTimeBusStationItem(
                    station=station,
                    bus=[],
                )
            )
            if not is_last:
                items.append(
                    RealTimeBusSpaceItem(
                        sort=station.Sort,
                        distance=0,
                        bus=[],
                    )
                )
        for index, station in enumerate(items):
            if station.type == "space":
                prev_item = items[index - 1]
                assert prev_item.type == "station"
                next_item = items[index + 1]
                assert next_item.type == "station"
                station.distance = haversine_distance(
                    lon1=prev_item.station.LatLng.longitude,
                    lat1=prev_item.station.LatLng.latitude,
                    lon2=next_item.station.LatLng.longitude,
                    lat2=next_item.station.LatLng.latitude,
                )

        return cls(
            items=items,
            bus_line=bus_line,
            bus_list=[],
            at_sort=at_station.Sort,
        )


if __name__ == "__main__":
    bus_line = client.get_line_list(
        LineListRequest(
            Line_Id=1,
            Line_Type=LineTypeEnum.DOWN,
        )
    ).value[0]
    station_list = client.get_list_by_line(
        ListByLineRequest(
            Line_Id=bus_line.Line_Id,
            Line_Type=bus_line.Line_Type,
        )
    ).value
    # at_station_list = [i for i in station_list if i.Station_Name == ""]
    # at_station = next(iter(at_station_list), station_list[-1])
    at_station = station_list[len(station_list) // 2]
    realtime_bus = RealTimeBus.new(
        bus_line=bus_line,
        station_list=station_list,
        at_station=at_station,
    )

    while True:
        print("=" * 80)
        print(realtime_bus.bus_line.Line_Name, realtime_bus.bus_line.Line_Type)
        print(
            realtime_bus.bus_line.Start_Station_Name,
            "开往",
            realtime_bus.bus_line.End_Station_Name,
        )
        print(
            "首",
            realtime_bus.bus_line.Start_Time.strftime("%H:%M"),
            "末",
            realtime_bus.bus_line.End_Time.strftime("%H:%M"),
        )
        bus_list = client.get_bus_list(
            BusListRequest(
                Line_Id=bus_line.Line_Id,
                Line_Type=bus_line.Line_Type,
            )
        ).value
        realtime_bus.set_bus_list(bus_list)
        for bus, stop_count, totle_time in realtime_bus.cacl_time():
            print(f"{bus.BusNo} {stop_count} 站 {totle_time:.1f} 分钟")
        print("-" * 80)
        for item in realtime_bus.items:
            match item.type:
                case "station":
                    print(
                        item.station.Sort,
                        item.station.Station_Name,
                        "*" if realtime_bus.at_sort == item.station.Sort else "",
                        " ".join([b.BusNo for b in item.bus]),
                    )
                case "space":
                    if item.bus:
                        print(" ".join([b.BusNo for b in item.bus]))
        time.sleep(5)
