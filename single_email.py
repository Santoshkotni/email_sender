#import modules
import smtplib #for simple mail transfer protocol
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


#configuration 
sender_email= "kotnisantosh757@gmail.com" # type: ignore
sender_password= "mnmn lxek heye bzkb" # type: ignore
smtp_server= "smtp.gmail.com" # type: ignore
smtp_port= 587 # type: ignore

#creating single sender function 
def single_email_sender(to_email:str,subject:str,body:str):
    # Create the email msg
    msg = MIMEMultipart()
    msg['To'] = to_email
    msg['From'] = sender_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        #create a server connection
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls() #server starts with secuerly
        server.login(sender_email, sender_password)#login of sender email

        # Send the email
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit() #server closes
        print(f"email sent successfully to {to_email}")
    except Exception as e:
        print(f"failed to send email to {to_email} and error: {e}")
  #function ends here
