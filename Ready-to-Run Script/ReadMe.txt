The script does this:

Loads your screenshot exactly as-is
Does NOT modify or crop it
Places it onto a new canvas
Adds shadow
Saves the result


---

python .\generate-preview-light-shadow.py --input .\screenshot-demo.png --output .\light.png

python .\generate-preview.py --input .\light.png --output .\final.png