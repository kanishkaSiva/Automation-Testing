import requests
# def test(url):
#     response=requests.get(url)
#     if response.status_code==200:
#         print("Pass")
#     else:
#         print("Fail")
# test("https://jsonplaceholder.typicode.com/posts/1")


# def post(url):
#         data={
#             "title": "shree",
#             "body" : "xyz",
#             "userID":888
#         }
#         response=requests.post(url,json=data)
#         print(response.status_code)
#         print(response.json())
# post("https://jsonplaceholder.typicode.com/posts/")


# class API:
#     def validate(self):
#         response=requests.get(url)
#         print(response.status_code)
#         print(response.elapsed.total_seconds())
#         print(response.json())
# url="https://jsonplaceholder.typicode.com/posts/1"
# obj=API()
# obj.validate()