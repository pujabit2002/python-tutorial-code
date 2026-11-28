pythonmarks={"maths":90, "phy":78, "che":89, "bio":85, "hindi":87}

#len() - number of key-value pairs
print(len(pythonmarks))

#sum() on values
print(sum(pythonmarks.values()))

#min() and max() on values
print(min(pythonmarks.values()))
print(max(pythonmarks.values()))

#min() and max() on keys (by default it uses keys, sorted alphabetical)
print(min(pythonmarks))
print(max(pythonmarks))

#sorted() on keys - return a sorted list of keys
print(sorted(pythonmarks))
