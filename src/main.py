import json
import requests
import os

def main(context):

    try:
        data = json.loads(context.req.body)

        email = data["email"]
        driverName = data["driverName"]
        startLocation = data["startLocation"]
        endLocation = data["endLocation"]
        rideDate = data["rideDate"]
        rideTime = data["rideTime"]
        seats = data["seats"]
        price = data["price"]

        BREVO_API_KEY = os.environ["BREVO_API_KEY"]

        url = "https://api.brevo.com/v3/smtp/email"

        headers = {
            "accept": "application/json",
            "api-key": BREVO_API_KEY,
            "content-type": "application/json"
        }

        payload = {
            "to": [{
                "email": email
            }],
            "templateId": 1,
            "params": {
                "driverName": driverName,
                "startLocation": startLocation,
                "endLocation": endLocation,
                "rideDate": rideDate,
                "rideTime": rideTime,
                "seats": seats,
                "price": price,
                "appName": "Tiaro"
            }
        }

        response = requests.post(url, headers=headers, json=payload)

        return context.res.json({
            "success": True,
            "brevoResponse": response.json()
        })

    except Exception as e:

        return context.res.json({
            "success": False,
            "error": str(e)
        })