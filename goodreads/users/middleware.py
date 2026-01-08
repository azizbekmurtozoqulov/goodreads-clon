class MyMiddleware:
    def __init__(self, get_response):
        # get_response argumentini qabul qilish shart!
        self.get_response = get_response

    def __call__(self, request):
        # Bu yerda request view-ga borishidan oldingi mantiq

        response = self.get_response(request)

        # Bu yerda response qaytayotgan paytdagi mantiq
        return response