import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from schema import FlightDetails
from pydantic import ValidationError

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Tool schema
flight_schema = {
    "name": "extract_flight_details",
    "description": "Extract flight booking details",
    "parameters": {
        "type": "object",
        "properties": {
            "from_": {"type": "string"},
            "to": {"type": "string"},
            "date": {"type": "string"},
            "passengers": {"type": "integer"}
        }
    }
}


def agent_loop():
    collected_data = {}

    while True:
        user_input = input("User: ")

        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Extract flight booking details from user input. "
                        "Use the provided function if relevant information exists."
                    )
                },
                {"role": "user", "content": user_input}
            ],
            tools=[{"type": "function", "function": flight_schema}],
            tool_choice="auto"
        )

        message = response.choices[0].message
        # print("Message:",message)
        # --- TOOL CALL HANDLING ---
        if message.tool_calls:
            args = message.tool_calls[0].function.arguments
            # print("Args:",args)
            # Normalize to dict
            data = json.loads(args) if isinstance(args, str) else args
            # print("DATA:",data)
        else:
            print("No structured data extracted. Please provide booking details.")
            continue

        # --- VALIDATION (Pydantic) ---
        try:
            validated = FlightDetails(**data)
            clean_data = validated.model_dump(exclude_none=True)
        except ValidationError as e:
            print("Validation error:", e)
            continue

        # --- MERGE MEMORY ---
        collected_data.update(clean_data)

        # --- CHECK MISSING ---
        required = ["from_", "to", "date", "passengers"]
        missing = [f for f in required if f not in collected_data]

        if missing:
            # print(f"Missing fields: {missing}")
            print("Please provide:", ", ".join(missing))
            continue

        # --- FINAL OUTPUT ---
        print("\nFinal structured data:")
        print(collected_data)
        break


if __name__ == "__main__":
    agent_loop()