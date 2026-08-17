"""Faker provider for states/territories of Australia, Japan and the United States.

Japanese prefectures use the JIS X 0401 number codes (01-47) as defined by
ISO 3166-2:JP (https://en.wikipedia.org/wiki/ISO_3166-2:JP).
"""

from faker.providers import BaseProvider

_AU_STATES = {
    "New South Wales": "NSW",
    "Victoria": "VIC",
    "Queensland": "QLD",
    "Western Australia": "WA",
    "South Australia": "SA",
    "Tasmania": "TAS",
    "Australian Capital Territory": "ACT",
    "Northern Territory": "NT",
}

# Japanese prefectures mapped to their JIS X 0401 number code (ISO 3166-2:JP).
_JP_PREFECTURES = {
    "Hokkaido": "01",
    "Aomori": "02",
    "Iwate": "03",
    "Miyagi": "04",
    "Akita": "05",
    "Yamagata": "06",
    "Fukushima": "07",
    "Ibaraki": "08",
    "Tochigi": "09",
    "Gunma": "10",
    "Saitama": "11",
    "Chiba": "12",
    "Tokyo": "13",
    "Kanagawa": "14",
    "Niigata": "15",
    "Toyama": "16",
    "Ishikawa": "17",
    "Fukui": "18",
    "Yamanashi": "19",
    "Nagano": "20",
    "Gifu": "21",
    "Shizuoka": "22",
    "Aichi": "23",
    "Mie": "24",
    "Shiga": "25",
    "Kyoto": "26",
    "Osaka": "27",
    "Hyogo": "28",
    "Nara": "29",
    "Wakayama": "30",
    "Tottori": "31",
    "Shimane": "32",
    "Okayama": "33",
    "Hiroshima": "34",
    "Yamaguchi": "35",
    "Tokushima": "36",
    "Kagawa": "37",
    "Ehime": "38",
    "Kochi": "39",
    "Fukuoka": "40",
    "Saga": "41",
    "Nagasaki": "42",
    "Kumamoto": "43",
    "Oita": "44",
    "Miyazaki": "45",
    "Kagoshima": "46",
    "Okinawa": "47",
}

_US_STATES = {
    "Alabama": "AL",
    "Alaska": "AK",
    "Arizona": "AZ",
    "Arkansas": "AR",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Delaware": "DE",
    "Florida": "FL",
    "Georgia": "GA",
    "Hawaii": "HI",
    "Idaho": "ID",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maine": "ME",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Montana": "MT",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Hampshire": "NH",
    "New Jersey": "NJ",
    "New Mexico": "NM",
    "New York": "NY",
    "North Carolina": "NC",
    "North Dakota": "ND",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Rhode Island": "RI",
    "South Carolina": "SC",
    "South Dakota": "SD",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Vermont": "VT",
    "Virginia": "VA",
    "Washington": "WA",
    "West Virginia": "WV",
    "Wisconsin": "WI",
    "Wyoming": "WY",
    "District of Columbia": "DC",
}


class StatesProvider(BaseProvider):
    """Generate states/territories for Australia, Japan and the United States."""

    # TODO: get the abbr from the state name
    def au_state(self) -> str:
        """A random Australian state or territory name."""
        return self.random_element(tuple(_AU_STATES.keys()))

    def au_state_abbr(self) -> str:
        """A random Australian state or territory abbreviation (e.g. NSW)."""
        return self.random_element(tuple(_AU_STATES.values()))

    def jp_state(self) -> str:
        """A random Japanese prefecture name (in romanji)."""
        return self.random_element(tuple(_JP_PREFECTURES.keys()))

    def jp_state_abbr(self) -> str:
        """A random Japanese prefecture's ISO 3166-2:JP number code (01-47)."""
        return self.random_element(tuple(_JP_PREFECTURES.values()))

    def us_state(self) -> str:
        """A random US state (or the District of Columbia) name."""
        return self.random_element(tuple(_US_STATES.keys()))

    def us_state_abbr(self) -> str:
        """A random US state (or DC) postal abbreviation (e.g. CA)."""
        return self.random_element(tuple(_US_STATES.values()))
