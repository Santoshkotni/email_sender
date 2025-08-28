import single_email

#create bulk email sender function
def send_bulk_emails(emails:list, subject:str, body:str):
    for email in emails:
        #call single email sender function
        single_email.single_email_sender(
            to_email=email,
            subject=subject,
            body=body
        )
