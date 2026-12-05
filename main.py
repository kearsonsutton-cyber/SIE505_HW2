# Classes
class Rider():
    def __init__(self, id, membership):
        self.id = id
        self.membership = membership

    def is_member(self):
        return True if self.membership == "Member" else False

class Trip():
    def __init__(self, trip_id, rider_id, start_station, end_station, duration_minutes, distance_km):
        self.id = trip_id
        self.rider_id = rider_id
        self.start_station = start_station
        self.end_station = end_station
        self.duration = duration_minutes
        self.distance_km = distance_km
        self.fare: float = 0
    
    def is_long(self):
        return True if self.duration > 30 else False

class Station():
    def __init__(self, station_id, name, zone):
        self.id = station_id
        self.name = name
        self.zone = zone

def main():
    print('(SIE 505 HW 2) Program Runs')

    # (rider_id, membership)
    riders = [
        Rider("R1", "Member"),
        Rider("R2", "Casual"),
        Rider("R3", "Member"),
        Rider("R4", "Casual"),
        Rider("R5", "Member"),
        Rider("R6", "Member"),
        Rider("R7", "Casual")
    ]

    # (trip_id, rider_id, start_station, end_station,
    #  duration_minutes, distance_km)
    trips = [
        Trip("T01", "R1", "S1", "S4", 12, 2.4),
        Trip("T02", "R2", "S4", "S2", 38, 6.1),
        Trip("T03", "R1", "S4", "S6", 32, 4.5),
        Trip("T04", "R3", "S5", "S1",  8, 1.3),
        Trip("T05", "R2", "S2", "S8", 46, 7.8),
        Trip("T06", "R4", "S6", "S3", 20, 3.1),
        Trip("T07", "R3", "S1", "S2", 18, 2.0),
        Trip("T08", "R1", "S7", "S2", 41, 5.0),
        Trip("T09", "R5", "S3", "S5", 27, 3.8),
        Trip("T10", "R5", "S5", "S1", 35, 5.2),
        Trip("T11", "R4", "S2", "S4", 11, 2.1),
        Trip("T12", "R6", "S8", "S3", 30, 4.1),
        Trip("T13", "R3", "S1", "S7", 51, 8.2),
        Trip("T14", "R6", "S4", "S6", 24, 3.6),
        Trip("T15", "R7", "S7", "S4", 16, 2.3),
        Trip("T16", "R5", "S2", "S3",  9, 0.9),
        Trip("T17", "R3", "S6", "S2", 22, 3.4),
        Trip("T18", "R7", "S8", "S1", 39, 6.4)
    ]

    # (station_id, name, zone)
    stations = [
        Station("S1", "Market", "Downtown"),
        Station("S2", "Library", "Downtown"),
        Station("S3", "Central Station", "Downtown"),
        Station("S4", "University Library", "Campus"),
        Station("S5", "Cafeteria", "Campus"),
        Station("S6", "West Park", "Old Town"),
        Station("S7", "Stadium", "Old Town"),
        Station("S8", "Pier", "Waterfront")
    ]

    riders_by_id = {r.id: r for r in riders}
    stations_by_id = {s.id: s for s in stations}

    # P2.1 Filter Members with Long Trips
    long_member_trips = [
        t.rider_id
        for t in trips
        if riders_by_id[t.rider_id].is_member()
        and t.is_long()
    ]
    # Trips => Long_trips : IsLong(T) ^ Member(T.Rider)
    print('(Long Trip Members)', long_member_trips)
    
    # P2.2 Charge Function
    # If rider is member, shave off 30 minutes. But if that leads to a negative value, then the lowest should be
    # set to 0.
    def charge(trip):

        rider = riders_by_id[trip.rider_id]

        if rider.is_member():
            return round(max(trip.duration - 30, 0) * 0.10, 2)
        return round(trip.duration * 0.20, 2)

    charges = list(map(lambda t: (t.id, charge(t)), trips))
    print("(Trip Charges)", charges)


    # Filter long trip takers. This can also be used for a list of riders.

    def pair_by_end_location(trips, end_station):
        return [
            (t.rider_id, t.end_station)
            for t in trips
            if riders_by_id[t.rider_id].is_member()
            and stations_by_id[t.end_station].zone == end_station
            ]

    # P2.3 Member trips going downtown
    downtown_pairs = pair_by_end_location(trips, "Downtown")
    # List comprehension that, for every trip, checks if the rider is a member and if the end station is
    # downtown. If so, return a tuple of (rider_id, end_station)
    print('(Downtown Pairs)', downtown_pairs)

    def get_members_from_start(trips, start):
        return [t.rider_id
        for t in trips
        if riders_by_id[t.rider_id].is_member()
        and stations_by_id[t.start_station].zone == start
        and t.is_long()]
    campus_members = get_members_from_start(trips, "Campus")
    print ('(Campus Pairs)', campus_members)
             

if __name__ == '__main__':
    main()