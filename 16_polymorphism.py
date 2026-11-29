class Email:
    def send(self, message):
        print("Email:", message)


class SMS:
    def send(self, message):
        print("SMS:", message)


class WhatsApp:
    def send(self, message):
        print("WhatsApp:", message)


def notify(channel, message):
    channel.send(message)


notify(Email(), "Your order is confirmed")
notify(SMS(), "OTP is 4821")
notify(WhatsApp(), "Delivery is on the way")
