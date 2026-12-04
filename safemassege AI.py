print("Welcome to Safe Massege AI!")
while True:
    message=input("Enter your message:")
    if message =="stop":
       print("Safe message AI stopped.")
       break

    if ("bank" in message or "password" in message or "verification" in message):
       print("WARNING!")
       print("Risk level:HIGH")
       print("Never share your private information.")
    elif"urgent" in message or "click this link" in message:
       print("CAUTION!")
       print("Risk level:MEDIUM")
       print("Check this message carefully.")
          
    else:
       print("Safe message")
       print("Risk level:LOW")
    
    

    

    
