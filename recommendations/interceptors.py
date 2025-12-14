from grpc_interceptor import ServerInterceptor


class ErrorLogger(ServerInterceptor):
    """
    Interceptor/Middleware to monitor errors raised in a service
    """
    def intercept(self, method, request, context, method_name):
        try:
            return method(request, context)
        except Exception as e:
            self.log_error(e)
            raise
    
    def log_error(self, e: Exception) -> None:
        # Handle error logging here
        pass
