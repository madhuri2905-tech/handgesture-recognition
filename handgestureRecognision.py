#importing cv2- computer vision and mediapipe
import cv2
import mediapipe as mp

#gives access to hand detection
mp_hands = mp.solutions.hands
#helps draw hand landmarks on screen
mp_drawing = mp.solutions.drawing_utils

#captures the vedio from the camera which is the first one as the no. given in the brackets is 0
cap = cv2.VideoCapture(0)

#defining a variable count_fingers which has the landmarks in it
def count_fingers(landmarks):
    #has all fingers stored in it
    fingers = []
    #checks if the finger is open or not based on the position of x coordinate-thumb
    if landmarks[4].x < landmarks[3].x:
        fingers.append(1)
    else:
        fingers.append(0)    
    tips = [8,12,16,20]
    for tip in tips:
        #checks if the finger is open or closed on the position of it on the y coordinate
        if landmarks[tip].y < landmarks[tip-2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers      

#detects the hand - (max_num_hands:as it is given 1 here the computer detects 1 hand which is the maximum, 
# min_detection_confidence: it has the minimum confidence score to detect the object - here a hand
# if it is less than the minimum score it cannot detect the object
#min_tracking_confidence: helps in the tracking of the hand landmarks
# it also checks if the hand landmarks detection is successful
#the the value is less than the min range the tracking of the landmarks can be wrong
# these parameters help in the detection of the hand and it's landmarks)
with mp_hands.Hands(max_num_hands=1, min_detection_confidence = 0.7, min_tracking_confidence = 0.7) as hands:
#min_detection_confidence - min confidence needed to detect if the gives object is a hand
#it should be exact 70% - if more it cant detect lot of hands if less it can detecting everything as hands
#same with the min_tracking_confidence

#starting an infinite loop which captures the frame and detects the landmarks on the hand
    while True:
        #tells if the frame is captured successfully
        #the ret - gives true or false based on weather if the frame is captured
        #if it false it is going to give the message - 'frame not captures'
        #then it breaks the loop
        ret,frame = cap.read()
        #the condition in which the message is printed when the frame isn't captured
        if not ret:
            print("frame not captured")
            break
        #gets the height , width and color(bgr form) of the hand detected
        h,w,c = frame.shape
        #converts bgr to rgb as mediapipe works with it
        #mediapipe cannot work with bgr(for cv2)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        #capturing the hand
        #which is in form of rgb
        results = hands.process(rgb)
        #a nul string which stores all the gestures in it
        gesture = ''
        #Checks if any hand is found
        if results.multi_hand_landmarks:
            #starting a loop
            for hand_landmarks in results.multi_hand_landmarks:
                #draws the dots on the hand(landmarks)
                mp_drawing.draw_landmarks(frame,hand_landmarks,mp_hands.HAND_CONNECTIONS)
                #stores all the dots-21
                landmarks = hand_landmarks.landmark

                fingers = count_fingers(landmarks)
                total_fingers = sum(fingers)

#identifies the type of gesture based on no. of fingers opened and closed
                # the condition says that the total fingers = 0 that means -
                #there are no fingers which are opened so a fist
                if total_fingers == 0:
                    gesture = 'fist'
                #this condition is just like the above one but vise versa    
                elif total_fingers == 5:
                    gesture = 'open palm' 
                #this condition says that thumb finger(fingers[0]) is opened so its thumbs up   
                # it also says the total fingers == 1 
                elif fingers[0] == 1 and total_fingers == 1:
                    gesture = 'thumbs up' 
                #this condition says that index finger and middle finger and open so it's victory symbol
                #it says total fingers == 2     
                elif fingers[1] == 1 and fingers[2] == 1 and total_fingers == 2:
                    gesture = 'victory symbol'  
                #this conditions states that the index finger is open and total fingers == 1
                # so it's pointing upward gesture    
                elif fingers[1] == 1 and total_fingers == 1:
                    gesture = 'pointing upwards'
                #this else basically is printed when neither of the above gestures are put but a unknow one is kept    
                else:
                    #it prints unknown
                    gesture = 'unknown'
        #this prints whatever is written it gesture with color and size given to            
        cv2.putText(frame,gesture,(10,50),cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,255,0),3)            


                      #displaying the video with title - 'hand gesture recognition'       
        cv2.imshow("hand gesture recognition",frame)
        #checks if user clicks 'q' on the keyboard, if yes - then all tabs will close
        if cv2.waitKey(1) == ord('q'):
            #loop breaks
            break 
cap.release()

cv2.destroyAllWindows()
