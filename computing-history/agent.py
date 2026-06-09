# Before running the sample:
#    pip install azure-ai-projects>=2.1.0

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://preciousngelale-9422-resource.services.ai.azure.com/api/projects/preciousngelale-9422"

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

my_agent = "computing-historian"
my_version = "1"

openai_client = project_client.get_openai_client()


def main():
    print("Type your prompt for the agent. Enter 'quit' to exit.")

    while True:
        user_prompt = input("\nYour prompt: ").strip()

        if user_prompt.lower() == "quit":
            print("Goodbye!")
            break

        if not user_prompt:
            print("Please enter a non-empty prompt.")
            continue

        response = openai_client.responses.create(
            input=[{"role": "user", "content": user_prompt}],
            extra_body={
                "agent_reference": {
                    "name": my_agent,
                    "version": my_version,
                    "type": "agent_reference",
                }
            },
        )

        print("\nAgent response:")
        print(response.output_text)
        print("-" * 60)


if __name__ == "__main__":
    main()


