# Classes
class Rider():
    def __init__(self, id, membership):
        self.id = id
        self.membership = membership
        self.trips = []
        self.long_trip_taken = False
        self.fare = 0

    # Classify if a rider has taken a trip
    def assign_trip(self, trip):
        self.trips.append(trip)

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

    # Empty list of fares not yet calculated
    fares = []

    print('(SIE 505 HW 2) Program Runs')

    # Filter long trip takers. This can also be used for a list of riders.
    long_trips = filter(lambda t: t in trips and t.is_long(), trips) 
    for t in long_trips:
        print(f'(Filter Long Trips) {t.id} with length {t.duration}')
    

    # Call assign charge function
    for t in trips:
        for r in riders:
            if taken_by(t, r):
                t.fare = charge(t, r)
                # print(f'(Assigning the Fare){t.id} has a fare of {t.fare}')


def assign_trips(_riders, _trips):
    for _r in _riders:
        for _t in _trips:
            if taken_by(_t, _r):
                _r.assign_trip(_t)

def charge(_trip, _rider):
    total_fare = 0
    chargeable_time = _trip.duration
    per_minute = 0.1 if _rider.is_member() else 0.2
    # The fare is 0.1 cents if rider is a member, and 0.2 if rider isn't.

    if _rider.is_member():
        if _trip.is_long():
            chargeable_time -= 30
        else:
            per_minute = 0
            # Do not charge member if trip isn't over 30 minutes
    total_fare += per_minute * _trip.duration
    return round(total_fare, 2)

def taken_by(_trip, _rider):
    # Return true if _trip.rider_id == _rider.id
    return True if _trip.rider_id == _rider.id else False
 

# Assigns one of three fare categories. 'Included', 'member surcharge' and 'casual fare'.
#   Included = Rider is a member
#   Member_Surcharge: Applied if rider's trip is longer than 30 minutes. 
            
             

if __name__ == '__main__':
    main()