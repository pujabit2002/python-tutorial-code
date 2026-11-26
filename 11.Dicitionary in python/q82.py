"""
Q82: World Capitals (HW)
Create a dictionary mapping five countries to their capital cities. Iterate
through this dictionary using the items() method and print each pair in
the format: Country → Capital
"""
#1st method
mapping={"china":"shanghai", "india":"Delhi", "japan":"Tokyo", "united states":"New york city", "Brazil":"Sao Paulo"}
for detail in mapping.items():
    countries=detail[0]
    cities=detail[1]
    print(f"countries: {countries} -> cities: cities")


#2nd method
mapping={"china":"shanghai", "india":"Delhi", "japan":"Tokyo", "united states":"New york city", "Brazil":"Sao Paulo"}
for countries,cities in mapping.items():
   
    print(f"countries: {countries} -> cities: cities")