from app.agents.sql_agent import run_sql_agent


def main():

    print("📊 SQL Agent Ready (type exit)\n")

    while True:

        query = input("Ask: ")

        if query == "exit":
            break

        answer = run_sql_agent(query)

        print("\nAI:", answer, "\n")


if __name__ == "__main__":
    main()
