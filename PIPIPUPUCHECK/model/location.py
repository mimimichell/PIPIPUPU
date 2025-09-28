class Location:
    def __init__(self, latitude, longitude, address, description=""):
        self.latitude = latitude
        self.longitude = longitude
        self.address = address
        self.description = description
        self.id = None

    def __str__(self):
        return f"Location(id={self.id}, address={self.address})"