import smtplib
import pandas



import datetime as dt

my_email = "xyz@gmail.com"
password= "arok vlbl imsj jqoj" #this is randomly created pass

now= dt.datetime.now()
year = now.year
month = now.month

data = pandas.read_csv("birthdays.csv")
birthday_dict_list= data.to_dict(orient="records")
for person in birthday_dict_list:
    if person["month"] == now.month and person["day"] == now.day:
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(from_addr=my_email, to_addrs=person["email"],msg=f"Subject:Happy Birthday {person['name']}!\n\nHappy Birthday {person['name']}! Wish you a great year ahead.")


#you have to make a file called birthdays.csv and make rows of name, email adress, month ,date of birthday and then import it here using pandas.
