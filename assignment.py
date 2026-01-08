def catalog_animals(tag_data):
    animal_chip_id={each_animal_dict.get("chip_id"): each_animal_dict.get("species")   for each_animal_dict in tag_data}
    return animal_chip_id

def process_sightings(animal_catalog, detected_chips):
    unseen_animals=set(animal_catalog)-set(detected_chips)
    unknown_signals=set(detected_chips)-set(animal_catalog)
    return unseen_animals, unknown_signals
def alert_missing(animal_catalog, unseen_set):
    list_missing=[f"NOT SEEN: {animal_catalog.get(animal_id)} (ID: {animal_id})" for animal_id in unseen_set]
    list_missing.sort(key=lambda info_missing: info_missing[10:])
    return list_missing

def main(tag_data, detected_chips):
    animal_catalog=catalog_animals(tag_data)
    unseen_set, unknown_signals= process_sightings(animal_catalog, detected_chips)
    resulting=alert_missing(animal_catalog, unseen_set)
    print(f"Unseen Animals: {unseen_set}")
    print(f"Unknown Signals: {unknown_signals}")
    return f"Report:  {resulting}"

tags = [
    {'chip_id': "WOLF-01", 'species': "Grey Wolf"},
    {'chip_id': "BEAR-09", 'species': "Brown Bear"},
    {'chip_id': "DEER-55", 'species': "Elk"}
]

sightings = ["WOLF-01", "DEER-55", "UFO-99"]
main_func=main(tags, sightings)
print(main_func)

large_tags = [
    {'chip_id': "EAGLE-01", 'species': "Eagle"},
    {'chip_id': "LION-07", 'species': "Lion"},
    {'chip_id': "ELEPHANT-02", 'species': "Elephant"},
    {'chip_id': "ZIBRA-22", 'species': "Zebra"},
    {'chip_id': "EAGLE-02", 'species': "Eagle"}, # Duplicate species, different ID
    {'chip_id': "RHINO-10", 'species': "Rhino"},
    {'chip_id': "WOLF-05", 'species': "Grey Wolf"},
    {'chip_id': "TIGER-11", 'species': "Tiger"},
    {'chip_id': "DEER-99", 'species': "Elk"},
    {'chip_id': "FROG-01", 'species': "Tree Frog"}
]

# sightings has some known animals, some duplicates, and several unknown signals
large_sightings = [
    "EAGLE-01", "WOLF-05", "ZIBRA-22", "EAGLE-01", # Known
    "GHOST-99", "UNKNOWN-X", "SQUIRREL-01",        # Unknown signals
    "TIGER-11", "DEER-99"                          # Known
]

# Running your main function
print(main(large_tags, large_sightings))