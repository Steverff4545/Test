#MY POROGE REQUESTS
import requests
while True:
      print("====================================")
      print("       ADVANCED API MANAGER")
      print("====================================")
      print("1. Get Users")
      print("2. Get User Information")
      print("3. Get Posts")
      print("4. Search Posts")
      print("5. Create New Post")
      print("6. Update Post (PUT)")
      print("7. Edit Post (PATCH)")
      print("8. Delete Post")
      print("9. Check Website")
      print("10. Test HTTP Headers")
      print("11. Manage Cookies")
      print("12. Manage Sessions")
      print("13. Test Redirects")
      print("14. Download Image")
      print("15. Upload File")
      print("16. Test Authentication")
      print("17. Handle Errors")
      print("18. Save API Data")
      print("19. Test HTTP Methods")
      print("20. Exit")
      print("====================================")
      try:
            choice = int(input("Enter your choice (1-20):"))
      except ValueError:
            print("Please enter a number, not text")
            continue
      if choice == 1:
            url = "https://jsonplaceholder.typicode.com/users"
            response = requests.get(url)
            if response.status_code == 200:
                  users = response.json()
                  for user in users:
                        print("ID:", user["id"])
                        print("Name:", user["name"])
                        print("Username:", user["username"])
                        print("Email:", user["email"])
                        print("Phone:", user["phone"])
                        print("City:", user["address"]["city"])
            else:
                  print("Error:", response.status_code)
      elif choice == 2:
            try:
                  user_id = int(input("Enter user ID:"))
                  url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
                  response = requests.get(url)
                  if response.status_code == 200:
                        user = response.json()
                        print("ID:", user["id"])
                        print("Name:", user["name"])
                        print("Username:", user["username"])
                        print("Email:", user["email"])
                        print("Phone:", user["phone"])
                        print("City:", user["address"]["city"])
                  elif response.status_code == 404:
                        print("User not found.")
                  else:
                        print("Error:", response.status_code)
            except ValueError:
                  print("Please enter a valid number for user ID.")
            except requests.exceptions.RequestException:
                  print("An error occurred while making the request.")
      elif choice == 3:
                  try:
                        url = "https://jsonplaceholder.typicode.com/posts"      
                        response = requests.get(url,timeout=10)
                        if response.status_code == 200:
                                    d = response.json()
                                    for post in d[:10]:
                                          print("Post Id :", post["id"])
                                          print("userId:", post["userId"])
                                          print("Title:", post["title"])
                                          print("Body:", post["body"])
                  except requests.exceptions.RequestException:
                        print("An error occurred while making the request.")
      elif choice == 4:
             try:
                    user_id = int(input("Enter user ID "))
                    url = f"https://jsonplaceholder.typicode.com/posts"
                    response = requests.get(url, params={"userId" : user_id}, timeout=10)
                    if response.status_code == 200:
                           ss = response.json()
                           for post in ss:
                                  print("Post ID:", post["id"])
                                  print("Body:", post["body"])
                                  print("Title:", post["title"])
                    elif response.status_code == 404:
                        print("User not found.")
                    else:
                        print("Error:", response.status_code)
             except ValueError:
                        print("Please enter a valid number for user ID.")
             except requests.exceptions.RequestException:
                        print("An error occurred while making the request.")
      elif choice == 5:
             try:
                    url = "https://jsonplaceholder.typicode.com/posts"
                    title = input("Enter post title:")
                    body = input("Enter post body:")
                    data = {
                           "title" : title,
                           "body" : body,
                           "userId" : 1,
                    }
                    response = requests.post(url, json=data , timeout=10)
                    print(response.json())
                    print("Status Code:", response.status_code)
             except requests.exceptions.RequestException:
                              print("An error occurred while making the request.")
      elif choice == 6:
              try:
                     post_id = int(input("Enter post ID to update:"))
                     url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
                     title = input("Enter new title:")
                     body = input("Enter new body:")
                     data = {
                           "id" : post_id,
                           "title" : title,
                           "body" : body,
                           "userId" : 1,
                     }
                     response = requests.put(url, json=data , timeout=10)
                     if response.status_code == 200:
                           print("Post updated successfully.")
                           print(response.json())
                     elif response.status_code == 404:
                              print("Post not found.")
                     else:
                              print("Error:", response.status_code)
              except ValueError:
                        print("Please enter a valid number for post ID.")
              except requests.exceptions.RequestException:
                        print("An error occurred while making the request.")
      elif choice == 7:
             try:
                    post_id = int(input("Enter post ID:"))
                    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
                    title = input("Enter new title:")
                    data = {
                           "title" : title,
                    }
                    response = requests.patch(url,json=data, timeout=10)
                    if response.status_code == 200:
                           print("Post updated successfully.")
                           print(response.json())
                    elif response.status_code == 404:
                           print("Post not found.")
                    else:
                           print("Error:", response.status_code)
             except ValueError:
                    print("Please enter a valid number for post ID.")
             except requests.exceptions.RequestException:
                    print("An error occurred while making the request.")
      elif choice == 8:
             try:
                    post_id = int(input("Enter post ID to delete:"))
                    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
                    response = requests.delete(url, timeout=10)
                    print(response.text)
                    if response.status_code == 200:
                           print("Post deleted successfully.")
                    elif response.status_code == 404:
                           print("Post not found.")
                    else:
                           print("Error:", response.status_code)
             except ValueError:
                        print("Please enter a valid number for post ID.")
             except requests.exceptions.RequestException:
                    print('An error occurred while making the request.')
      elif choice == 9:
             try:
                    url = input("Enter website URL:")
                    response = requests.get(url, timeout=10)
                    if response.status_code == 200:
                           print("Website is reachable.")
                    elif response.status_code < 400:
                           print("Website is reachable.")
                    else:
                        print("Error:", response.status_code)
                    print("Response Headers:", response.headers)
                    print("Response Content:", response.text)
                    print("Response Time:", response.elapsed.total_seconds())
             except requests.exceptions.RequestException:
                        print("An error occurred while making the request.")
      elif choice == 10:
             try:
                    url = "https://httpbin.org/headers"
                    headers = {
                           "User-Agent" : "My Python App",
                           "Accept" : "application/json"
                    }
                    response = requests.get(url, headers=headers, timeout=10)
                    if response.status_code == 200:
                           print("Headers sent successfully.")
                    else:
                           print("Error:", response.status_code)
                    print("Response Headers:", response.headers)
                    print("Request Headers:", response.request.headers)
             except requests.exceptions.RequestException:
                        print("An error occurred while making the request.")


