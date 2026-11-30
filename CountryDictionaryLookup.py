# Look up a capital by country name.
country_dict = {
    "India": "New Delhi",
    "UK": "London",
    "USA": "Washington DC",
    "Japan": "Tokyo",
    "Pakistan": "Islamabad",
}


def get_country_capital(country):
    """Return the matching capital or a message if the country is unknown."""
    # get() avoids raising an error when the key does not exist.
    return country_dict.get(country, "Country not found")


# Call the function with "India" to demonstrate dictionary lookup.
print(get_country_capital("India"))
