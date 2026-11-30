#use add() for single elements, and
#update() for multiple elements for an iterable.
pythonfruits={"apple", "mango"}
pythonfruits.add("Kiwi")
pythonfruits.add("apple")
pythonfruits.add("apple")
pythonfruits.add("grapes")
pythonfruits.add("lichi")
print(pythonfruits)


# update method
pythonfruits1={"apple", "mango","lichi", "grapes"}
pythonfruits1.update(["Kiwi", "grape", "lichi"])
print(pythonfruits1)