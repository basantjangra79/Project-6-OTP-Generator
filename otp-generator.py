import random
import time

# For Windows terminal color support
try:
    from colorama import init, Fore, Style

    init()
except ImportError:
    # colorama not installed, fallback to plain colors
    class Fore:
        GREEN = "\033[92m"
        RED = "\033[91m"
        YELLOW = "\033[93m"
        BLUE = "\033[94m"
        CYAN = "\033[96m"
        RESET = "\033[0m"

    class Style:
        BRIGHT = "\033[1m"
        RESET_ALL = "\033[0m"

# Welcome message
print(
        Fore.CYAN
        + Style.BRIGHT
        + "=" * 35
        + "\n 🔐 Welcome to Secure Login System \n"
        + "=" * 35
        + Style.RESET_ALL
    )

email_attempts = 0

while True:
    try:
        if email_attempts >= 5:
            print(Fore.RED + "Too Many Wrong Attempts! Wait Sometime & Try Again Later." + Fore.RESET)
            exit()

        email = input(Fore.YELLOW + "\n📧 Enter your E-mail: " + Fore.RESET)

        if not email:
            print(
                Fore.RED + "\nE-mail Can't be Empty. Enter E-mail to Continue, You Have Limited Attempts!" + Fore.RESET
            )
            email_attempts += 1
            continue

        if len(email) < 5:
            print(Fore.RED + "\nEnter Proper E-Mail Address to Continue!" + Fore.RESET)
            email_attempts += 1
            continue

        if "." not in email:
            print(Fore.RED + "\nInvalid Mail! Character Missing in Mail." + Fore.RESET)
            email_attempts += 1
            continue

        if "@" not in email:
            print(Fore.RED + "\nInvalid Mail! Character Missing in Mail '@'." + Fore.RESET)
            email_attempts += 1
            continue

        at_pos = email.find("@")
        dot_pos = email.find(".", at_pos)

        if dot_pos == -1:
            print(Fore.RED + "Invalid Email! Missing domain extension." + Fore.RESET)
            continue

        if not email[at_pos + 1 : dot_pos]:
            print(Fore.RED + "Invalid Email! No Characters between @ and Domain." + Fore.RESET)
            continue
            
        otp = random.randint(1000, 9999)
        expiry_time = time.time() + 60
        attempts = 3

        print(
            Fore.BLUE
            + f"\n📩 OTP has been sent to your E-mail (Practice OTP: {otp}) Expires in 60 Seconds.\n"
            + Fore.RESET
        )

        while attempts > 0:
            user_otp = input(Fore.YELLOW + "🔢 Enter OTP: " + Fore.RESET)

            if time.time() > expiry_time:
                print(Fore.RED + "⏰ OTP expired. Please try again later." + Fore.RESET)
                break

            if user_otp == str(otp):
                print(Fore.GREEN + "\n🎉 Login Successful!" + Fore.RESET)
                print(Fore.CYAN + "✨ Welcome, You did it!" + Fore.RESET)
                break

            else:
                attempts -= 1
                print(Fore.RED + f"❌ Wrong OTP. Attempts left: {attempts}\n" + Fore.RESET)

        if attempts == 0:
            print(
                Fore.RED
                + "\n🔒 Too Many Wrong Attempts. Account Temporarily Locked."
                + Fore.RESET
            )

        # Instagram Credit Section
        print("\n" + Fore.CYAN + "=" * 35 + Fore.RESET)
        print(Fore.MAGENTA + "    📸 Follow on Instagram:" + Fore.RESET)
        print(Fore.MAGENTA + "     .---.  .---." + Fore.RESET)
        print(Fore.MAGENTA + "    |  _  \/  _  |" + Fore.RESET)
        print(
            Fore.MAGENTA
            + "    | | )    ( | |   "
            + Fore.YELLOW
            + Style.BRIGHT
            + "@Basantjangra79"
            + Style.RESET_ALL
        )
        print(Fore.MAGENTA + "    |  ~  /\  ~  |" + Fore.RESET)
        print(Fore.MAGENTA + "     '---'  '---'" + Fore.RESET)
        print(Fore.MAGENTA + "  📩 For Code: GitHub 🔗 in Bio  " + Fore.RESET)
        print(Fore.CYAN + "=" * 35 + "\n" + Fore.RESET)

        # Pause before restarting the loop
        input(Fore.BLUE + "Press Enter to Try again...[Ctrl + C] to Exit" + Fore.RESET)
        print("\n" * 2)

    except KeyboardInterrupt:
        print(Fore.GREEN + "\n\nProgram Gracefully Closed by User." + Fore.RESET)
        break
