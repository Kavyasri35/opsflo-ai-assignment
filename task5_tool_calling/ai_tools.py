
import ollama
import json

from pydantic import ValidationError

from .tools import (
    get_equipment_status,
    create_maintenance_ticket,
    check_spare_parts
)


available_tools = [

    {
        "type": "function",
        "function": {
            "name": "get_equipment_status",
            "description": (
                "Get equipment status. "
                "For EQ101 use equipment_name Motor. "
                "For EQ102 use equipment_name Temperature Sensor. "
                "Always provide both equipment_id and equipment_name."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "equipment_id": {
                        "type": "string",
                        "enum": ["EQ101", "EQ102"]
                    },
                    "equipment_name": {
                        "type": "string",
                        "enum": ["Motor", "Temperature Sensor"]
                    }
                },
                "required": [
                    "equipment_id",
                    "equipment_name"
                ]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "create_maintenance_ticket",
            "description": "Create a maintenance ticket",
            "parameters": {
                "type": "object",
                "properties": {
                    "equipment_id": {"type": "string"},
                    "complaint": {"type": "string"},
                    "priority": {
                        "type": "string",
                        "enum": ["High", "Medium", "Low"]
                    }
                },
                "required": [
                    "equipment_id",
                    "complaint",
                    "priority"
                ]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "check_spare_parts",
            "description": "Check spare parts availability",
            "parameters": {
                "type": "object",
                "properties": {
                    "part_name": {"type": "string"},
                    "quantity": {"type": "integer"}
                },
                "required": [
                    "part_name",
                    "quantity"
                ]
            }
        }
    }
]


tool_functions = {
    "get_equipment_status": get_equipment_status,
    "create_maintenance_ticket": create_maintenance_ticket,
    "check_spare_parts": check_spare_parts
}


def main():

    print("\n===== AI Tool Calling System =====")

    user_input = input("\nEnter your request: ")

    response = ollama.chat(
        model="qwen2.5:3b",

        messages=[
            {
                "role": "system",
                "content": """
                You are an equipment maintenance assistant.

                Available equipment:
                EQ101 - Motor
                EQ102 - Temperature Sensor

                Available spare parts:
                Motor Bearing, Temperature Sensor, Wire.

                Rules:
                - For EQ101, always use equipment_id EQ101
                  and equipment_name Motor.
                - For EQ102, always use equipment_id EQ102
                  and equipment_name Temperature Sensor.
                - Always provide every required argument.
                - Do not omit required fields.
                - Select the correct tool based on the user's request.
                - Do not invent missing information.
                """
            },
            {
                "role": "user",
                "content": user_input
            }
        ],

        tools=available_tools
    )

    if response.message.tool_calls:

        for tool_call in response.message.tool_calls:

            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print("\nAI Selected Tool:", tool_name)

            print("\nTool Arguments:")
            print(json.dumps(arguments, indent=4))

            function = tool_functions.get(tool_name)

            if function:

                try:

                    result = function(arguments)

                    print("\nTool Execution Result:")
                    print(json.dumps(result, indent=4))

                except ValidationError as error:

                    print("\nInput Validation Error:")
                    print(error)

    else:

        print("\nAI Response:")
        print(response.message.content)


if __name__ == "__main__":
    main()
