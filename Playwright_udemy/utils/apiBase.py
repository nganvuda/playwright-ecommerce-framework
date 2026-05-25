from http.client import responses

from playwright.sync_api import Playwright
order_payload = {"orders":[{"country":"Australia","productOrderedId":"6960eac0c941646b7a8b3e68"}]}

class APIutils:

    def getToken(self, playwright:Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com/")
        response = api_request_context.post("/api/ecom/auth/login",
                                 data={"userEmail": "1851011@kaplanstudent.edu.au","userPassword": "Iamqueen@000"})
        assert response.ok
        print(response.json())
        response_body = response.json()
        return response_body["token"]


    def createOrder(self, playwright: Playwright):
        token = self.getToken(playwright)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com/")
        response = api_request_context.post("/api/ecom/order/create-order",
                                 data=order_payload,
                                 headers={"Authorization": token,
                                          "content-type" : "application/json"
                                          })
        print(response.json())
        responseBody = response.json()
        return responseBody["orders"][0]