import requests
def get_random_fact():
    """Fetch a random dog fact from the dog API"""
    url = "https://dogapi.dog/api/v2/facts"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data['data'][0]['attributes']['body']
    else:
        return "Sorry, couldn't fetch a dog fact right now."
def main():
    print("Welcome to the Dog Fact Generator!")

    while True:
        user_input = input("Press Enter to get a new fact, or type 'q'/'exit' to quit: ").strip().lower()
        if user_input in ['q', 'exit']:
            print("Goodbye!")
            break
        fact = get_random_fact()
        print(fact)
if __name__ == "__main__":
    main()