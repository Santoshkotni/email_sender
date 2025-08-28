#import modules
import single_email
import send_bulk_email

#main function 
if __name__ == "__main__":
    print("welcome to the email sender through python script")
    subject = input("Enter the subject of the email: ")
    body = input("Enter the body of the email: ")
    print("select our operation\n 1. Single Email sender\n 2. Send Bulk Email")
    choice = int(input("please enter your operator 1 or 2: "))

    if choice == 1:
        email=input("enter recipient email address: ")
        single_email.single_email_sender(
            to_email=email,
            subject=subject,
            body=body
            ) 
    elif choice == 2:
        emails = list(map(str, input("Enter the recipient email addresses (comma separated): ").strip().split(",")))
        # Send bulk email function call
        send_bulk_email.send_bulk_emails(
            emails=emails,
            subject=subject,
            body=body
        )
    else:
        print("please select a valid choice as 1 or 2")
