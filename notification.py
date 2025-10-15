from kavenegar import *


def send_sms(text,phone):
    try :
        api = KavenegarAPI("Your API Key")
        params = { 'sender' : '2000660110', 'receptor': phone, 'message' : text }
        response = api.sms_send(params)

    except  APIException as e :
        print(e)   
    except HTTPException as e :
        print(e)  

