expected = ["page_01.tif", "page_02.tif", "page_03.tif", "page_04.tif"]
scanned = ["page_01.tif", "page_03.tif", "page_05.tif"]

expected_set = set(expected)
scanned_set = set(scanned)

 
matched = expected_set & scanned_set
missing = expected_set - scanned_set
unexpected = scanned_set - expected_set

print(f"Matched files: {sorted(matched)}")
print(f"Missing files: {sorted(missing)}")
print(f"Unexpected files: {sorted(unexpected)}")