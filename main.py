import base64
import cv2
import numpy as np

#Open files
fileName = "YOURFILENAME.jpg"
name = fileName[:fileName.find(".")]
img = cv2.imread(fileName)
outputFile = open(f"{name}.txt", "w")
outPutCode = ""

#Get initial width and length of image
rows, columns, junk = img.shape
limit = 50

#Determine how much to shrink image
if rows >= columns and rows > limit:
    print(int(limit / rows) * columns)
    img = cv2.resize(img, (int((limit / rows) * columns), limit))

elif columns > limit:
    img = cv2.resize(img, (limit, int((limit / columns) * rows)))

rows, columns, junk = img.shape
#print(rows, columns)

#Set First Pixel because road to gramby's does not allow the root part to have attachment attributes like usual
b,g,r = img[0][0]
partCode = f'[["Part",[],{{"RGB":[{r},{g},{b}]}}],'
outPutCode += partCode

#Loop through each pixel in the image
i = 0
j = 0
while i < rows:
    #Get actual pixel values
    j = 1
    b,g,r = img[i][j]

    #Set first block in row, which has special properties for alignment purposes
    indexAttachedTo = (i - 1) * columns + 1
    partCode = f'["Part",[["1","5",{indexAttachedTo}]],{{"OrientationX":-90,"OrientationZ":180,"RGB":[{r},{g},{b}]}}],'
    if indexAttachedTo > 0:
        outPutCode += partCode
        print(partCode)
    
    #Loop through each column
    while j < columns:
        #Get actual pixel values
        b,g,r = img[i][j]

        #Convert to Base64, add to blueprint
        indexAttachedTo = (columns * i) + j
        partCode = f'["Part",[["1","6",{indexAttachedTo}]],{{"RGB":[{r},{g},{b}]}}],'
        outPutCode += partCode
        print(partCode)
        j += 1
    i += 1

print("Dimensions:")
print(rows, columns)

#delete last comma, write last bracket
outPutCode = outPutCode[:-1]
outPutCode += "]"
outputFile.write(base64.b64encode(outPutCode.encode("utf-8")).decode("utf-8"))

outputFile.close()