import face_recognition
import imutils
import pickle
import time
import cv2
import os
import http.client, urllib.parse
import datetime
import csv

#set the previous number of faces
#equal to the current cumber of faces

pNum = 0
cNum = 0

#find path of xml file containing haarcascade file
cascPathface = os.path.dirname(cv2.__file__) + "/data/haarcascade_frontalface_alt2.xml"
print(cascPathface)
# load the harcaascade in the cascade classifier
faceCascade = cv2.CascadeClassifier(cascPathface)
print(faceCascade)
# load the known faces and embeddings saved in last file
data = pickle.loads(open('face_enc', "rb").read())
print(data)

#start the video capture!
print("Streaming started")
cap1 = cv2.VideoCapture(0)
# loop over frames from the video file stream
while True:
    # grab the frame from the threaded video stream
    ret, cap = cap1.read()
    gray = cv2.cvtColor(cap, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(gray,
                                         scaleFactor=1.1,
                                         minNeighbors=5,
                                         minSize=(60, 60),
                                         flags=cv2.CASCADE_SCALE_IMAGE)

    # convert the input frame from BGR to RGB
    rgb = cv2.cvtColor(cap, cv2.COLOR_BGR2RGB)
    # the facial embeddings for face in input
    encodings = face_recognition.face_encodings(rgb)
    names = []
    # loop over the facial embeddings incase
    # we have multiple embeddings for multiple fcaes
    for encoding in encodings:
       #Compare encodings with encodings in data["encodings"]
       #Matches contain array with boolean values and True for the embeddings it matches closely
       #and False for rest
        matches = face_recognition.compare_faces(data["encodings"], encoding)
        #set name =unknown if no encoding matches
        name = "Unknown"
        # check to see if we have found a match
        if True in matches:
            #Find positions at which we get True and store them
            matchedIdxs = [i for (i, b) in enumerate(matches) if b]
            counts = {}
            # loop over the matched indexes and maintain a count for
            # each recognized face
            for i in matchedIdxs:
                #Check the names at respective indexes we stored in matchedIdxs
                name = data["names"][i]
                #increase count for the name we got
                counts[name] = counts.get(name, 0) + 1

            #set name which has highest count
            name = max(counts, key=counts.get)

        # update the list of names
        names.append(name)
        # loop over the recognized faces
        for ((x, y, w, h), name) in zip(faces, names):
            # rescale the face coordinates
            # draw the predicted face name on the image
            cv2.rectangle(cap, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(cap, name, (x, y), cv2.FONT_HERSHEY_SIMPLEX,
             0.75, (0, 255, 0), 2)




    #set the current number of faces to the number of faces in the frame
    cNum = len(names)
    #if another face comes in the frame
    if pNum < cNum:

        #define markAttendance function
        def markAttendance(name):
            #read the attendance.csv file
            with open ('attendance.csv', 'r+') as f:
                myDataList = f.readlines()
                nameList = []
                for line in myDataList:
                    entry = line.split(',')
                    nameList.append(entry[0])
                    #if name is not already in attendance.csv
                if name not in nameList:
                    #write the Date,Hour:Mins:Secs to attendance.csv
                    now = datetime.datetime.now()
                    dtString = now.strftime('%D,%H:%M:%S')
                    f.writelines(f'\n{name},{dtString}')

        #run the funtion when name is equal to name
        markAttendance(name)

        #print student's name if present
        namestr = ""
        for i in names:
            namestr += i + ", "
        bodystr = namestr + "is present"
        print(bodystr)
        print('Press "Q" when attendance has been taken.')


#set the previous number of faces
#equal to the current number of faces
#before the loop repeats
    pNum = cNum

    cv2.imshow("Frame", cap)


    #if "q" is pressed, reset attendance file and end the program
    if cv2.waitKey(1) & 0xFF == ord('q'):
        with open('attendance.csv', 'w', newline='') as f:
            write = csv.writer(f)
            write.writerow(['Name', 'Date', 'Time'])
        break
cap1.release()
cv2.destroyAllWindows()