import requests

# response = requests.get("https://dummyjson.com/quotes/random")
# response.raise_for_status()
# data = response.json()
# print(f"-> {data['quote']} - {data['author']}")


def fetch(api):
    try:
        response = requests.get(api)
        response.raise_for_status()

        data = response.json()

        return data
    except requests.RequestException as error:
        print(f"Failed to fetch! Error: {error}")


def show_data(data):
    print("\n=============================")
    print(f"        {data[0]['show']['name']}")
    print("=============================")
    print(f"Url: {data[0]['show']['url']}")
    print(f"Language: {data[0]['show']['language']}")
    print("Genres: ")
    for genre in data[0]["show"]["genres"]:
        print("\t", genre)


if __name__ == "__main__":
    data = fetch("https://api.tvmaze.com/search/shows?q=girls")
    show_data(data)
