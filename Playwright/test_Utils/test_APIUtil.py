from playwright.sync_api import Playwright, expect, Expect, Page


class ApiUtils:
    payload = {
        "orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]
    }

    def getToken(self, playwright: Playwright):
        payload = {
            "userEmail": "bibhupandey763@gmail.com",
            "userPassword": "J2k5yrscs@12",
        }
        # request.new_context() creates an APIRequestContext for HTTP calls.
        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com/"
        )
        # post() sends an HTTP POST with JSON/data and optional headers.
        response = api_request_context.post(
            "/api/ecom/auth/login",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        assert response.ok
        responseBody = response.json()
        token = responseBody["token"]
        print("\n", token, "\n")
        return token

    def create_order(self, playwright: Playwright):
        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com/"
        )
        # Authorization and Content-Type are sent as HTTP headers.
        # response.ok is true for successful HTTP status codes.
        response = api_request_context.post(
            "/api/ecom/order/create-order",
            headers={
                "Content-Type": "application/json",
                "Authorization": self.getToken(playwright),
            },
            data=self.payload,
        )
        assert response.ok
        responseBody = response.json()
        return responseBody["orders"][0]
