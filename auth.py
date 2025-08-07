def auth_middleware(get_response):

    def middleware(request):
        print("middeware")
        response=get_response(request)
        return response
    return middleware