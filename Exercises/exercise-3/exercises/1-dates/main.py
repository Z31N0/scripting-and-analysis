from datetime import datetime #IMPORTANT: don't import anything else.

today = datetime.now() 

today_date = today.date()         #Example store the date representation of today

today_time = today.time()
today_weekday = today.weekday()
today_str = today.strftime("%A")
today_timestamp = int(today.timestamp())
today_iso = today.isoformat()
today_custom = today.strftime("%d-%b-%Y %H:%M:%S")

print(today_timestamp)