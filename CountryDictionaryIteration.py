# Iterate over countries and capitals separately.
country_dict = {
    "India": "New Delhi",
    "UK": "London",
    "USA": "Washington DC",
    "Japan": "Tokyo",
    "Pakistan": "Islamabad",
}

for country in country_dict:
    # Iterating over the dictionary directly returns each key.
    print(country)

for capital in country_dict.values():
    # values() returns all capital names stored in the dictionary.
    print(capital)
