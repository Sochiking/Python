import time  


ussd = "*344#"
user_ussd = input("Input USSD code: ")

if user_ussd == ussd:
    print("Welcome to MTN Data Shop.")
    print("Here you can get affordable data bundles.\n")

    print("1. Daily Plans")
    print("2. Weekly Plans")
    print("3. Monthly Plans")
    print("4. Social Bundles")
    print("5. Exit")

    user_choice = input("\nInput your choice number: ")

    # Daily Plans
    if user_choice == "1":
        print("\nDaily Data Bundles")
        print("1. 40MB for N50")
        print("2. 100MB for N100")
        print("3. 350MB for N200")
        print("4. 1GB for N300")

        daily = input("\nSelect plan number: ")

        print("\nProcessing your request...")
        time.sleep(3)  # Delay for 3 seconds

        if daily == "1":
            print("✅ You have successfully purchased 40MB for N50 (1 day validity).")
        elif daily == "2":
            print("✅ You have successfully purchased 100MB for N100 (1 day validity).")
        elif daily == "3":
            print("✅ You have successfully purchased 350MB for N200 (1 day validity).")
        elif daily == "4":
            print("✅ You have successfully purchased 1GB for N300 (1 day validity).")
        else:
            print("Invalid daily plan selection.")

    # Weekly Plans
    elif user_choice == "2":
        print("\nWeekly Data Bundles")
        print("1. 750MB for N500")
        print("2. 1.5GB for N1000")
        print("3. 6GB for N1500")
        print("4. 10GB for N2000")

        weekly = input("\nSelect plan number: ")

        print("\nProcessing your request...")
        time.sleep(3)

        if weekly == "1":
            print("✅ You have successfully purchased 750MB for N500 (7 days validity).")
        elif weekly == "2":
            print("✅ You have successfully purchased 1.5GB for N1000 (7 days validity).")
        elif weekly == "3":
            print("✅ You have successfully purchased 6GB for N1500 (7 days validity).")
        elif weekly == "4":
            print("✅ You have successfully purchased 10GB for N2000 (7 days validity).")
        else:
            print("Invalid weekly plan selection.")

    # Monthly Plans
    elif user_choice == "3":
        print("\nMonthly Data Bundles")
        print("1. 2.5GB for N1200")
        print("2. 6GB for N2500")
        print("3. 12GB for N3500")
        print("4. 20GB for N5000")
        print("5. 40GB for N10000")

        monthly = input("\nSelect plan number: ")

        print("\nProcessing your request...")
        time.sleep(3)

        if monthly == "1":
            print("✅ You have successfully purchased 2.5GB for N1200 (30 days validity).")
        elif monthly == "2":
            print("✅ You have successfully purchased 6GB for N2500 (30 days validity).")
        elif monthly == "3":
            print("✅ You have successfully purchased 12GB for N3500 (30 days validity).")
        elif monthly == "4":
            print("✅ You have successfully purchased 20GB for N5000 (30 days validity).")
        elif monthly == "5":
            print("✅ You have successfully purchased 40GB for N10000 (30 days validity).")
        else:
            print("Invalid monthly plan selection.")

    # Social Bundles
    elif user_choice == "4":
        print("\nSocial Bundles")
        print("1. WhatsApp - 25MB for N25 (1 day)")
        print("2. Facebook - 25MB for N25 (1 day)")
        print("3. Instagram - 20MB for N50 (1 day)")
        print("4. TikTok - 200MB for N100 (1 day)")

        social = input("\nSelect plan number: ")

        print("\nProcessing your request...")
        time.sleep(3)

        if social == "1":
            print("✅ WhatsApp plan activated: 25MB for N25 (1 day validity).")
        elif social == "2":
            print("✅ Facebook plan activated: 25MB for N25 (1 day validity).")
        elif social == "3":
            print("✅ Instagram plan activated: 20MB for N50 (1 day validity).")
        elif social == "4":
            print("✅ TikTok plan activated: 200MB for N100 (1 day validity).")
        else:
            print("Invalid social plan selection.")

    elif user_choice == "5":
        print("Thank you for using MTN Data Shop. Goodbye!")

    else:
        print("❌ Invalid menu selection.")

else:
    print(f"❌ Incorrect USSD. Use {ussd} for MTN Data Bundles.")
