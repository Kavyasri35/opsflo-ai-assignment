
def main():

    print("\n===== OpsFlo AI Maintenance System =====")

    print("\n1. Intelligent Maintenance Agent")
    print("2. AI Structured Tool Calling")

    choice = input("\nChoose a task (1 or 2): ")

    if choice == "1":

        from task1_maintenance_agent.main import main
        main()

    elif choice == "2":

        from task5_tool_calling.ai_tools import main
        main()

    else:

        print("Invalid choice. Select 1 or 2.")


if __name__ == "__main__":
    main()
