# using api like the good dog he is to fetch data
import requests

def get_random_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    respnse=requests.get(url)
    if respnse.status_code==200:
        joke_data=respnse.json()
        return f"{joke_data['setup']} {joke_data['punchline']}"
    else:
        return "failed to retrieve the joke"
def main():
    print("welcome to the random joke generator - this is not a scam company covering its crimes with jokes")
    while True:
        user_input=input("enter to get a new joke or press q to exit:").strip().lower()
        if user_input=="q":
            print("good riddance")
            break
        joke=get_random_joke()
        print(joke)
if __name__ == "__main__":
    main()
        