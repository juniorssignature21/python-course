import smtplib

to = input("Enter the recipients Email:\n")

content = input("Enter the content for mail:\n")

def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('chibuzor.john.2018@gmail.com', 'jyvitudywsscxict')
    server.sendmail('chibuzor.john.2018@gmail.com', to, content)
    server.close()
    
    
sendEmail(to, content)