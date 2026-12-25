entry = (
    "Microwave frozen edamame 150g (3 min) and a beaten egg (90 sec); "
    "fold in a tuna pouch, cucumber, soy, sesame and chili crisp over "
    "a rice cup: ~42g protein, 5 minutes, one bowl."
)
print(entry.strip())
try:
    with open("/output/entry.txt", "w") as fh:
        fh.write(entry)
except OSError:
    pass
