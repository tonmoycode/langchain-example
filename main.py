
from dotenv import load_dotenv
# import os // use it to print the OPENAI_API_KEY in console, with print statement in the main method , also commented here

load_dotenv()


def main():
    print("Hello from langchain-example!")
#    print(os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
