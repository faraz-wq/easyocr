import easyocr
reader = easyocr.Reader(['hi','en']) # this needs to run only once to load the model into memory
result = reader.readtext('74027a24-38b2-4c87-9ced-ab74615699e2.jpeg')
