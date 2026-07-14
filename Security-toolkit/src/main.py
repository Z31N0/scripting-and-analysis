#!/usr/bin/env python3
import mac_spoofing
import web_scraping
import fast_port_scanner
import file_transfer
import network_stress_tester
import wifi_deauther
import cookie_replay
import stego_crypt
import file_finder
import argparse
import os



def main():
    while True:
        # clean screen
        os.system('cls' if os.name == 'nt' else 'clear')
        print_banner()
        print(r"""
        1. Mac Spoofer (multiplatform)
        2. Web Scraper
        3. Fast Port Scanner
        4. File Transfer (Via SSH)
        5. Network Stress Tester
        6. Wifi Deauther
        7. Cookie Replayer
        8. File Encrypter and Image Steganography
        9. File Finder and Email extractor
        0. Exit
                """)
        choice = input("Select an option (0-9): ")

        match choice:
            case '0':
                print('Goodbye!')
                exit()
            case '1':
                mac_spoofing.main()
            case '2':
                web_scraping.main()
            case '3':
                fast_port_scanner.main()
            case '4':
                file_transfer.main()
            case '5':
                network_stress_tester.main()
            case '6':
                wifi_deauther.main()
            case '7':
                cookie_replay.main()
            case '8':
                stego_crypt.main()
            case '9':
                file_finder.main()
            case _:
                print("Wrong Option")

        input("Press Enter to continue...")


def print_banner():
    BANNER = r"""
                     ________  ___  ___  ________  ___        ________  
                    |\   ____\|\  \|\  \|\  ___  \|\  \      |\_____  \ 
                    \ \  \___|\ \  \\\  \ \____   \ \  \      \|___/  /|
                     \ \_____  \ \   __  \|____|\  \ \  \         /  / /
                      \|____|\  \ \  \ \  \  __\_\  \ \  \____   /  / / 
                        ____\_\  \ \__\ \__\|\_______\ \_______\/__/ /  
                       |\_________\|__|\|__|\|_______|\|_______||__|/   
                       \|_________|"""
    HEADER = """
                    ****************************************************************
                    * SH9L7 Hacking Toolkit                                        *
                    * Use it with permission and ethically                         *
                    * Made by Zeiniddin@Howest                                     *
                    ****************************************************************
                    """
    print(BANNER)
    print(HEADER)


import argparse

def run_tool_directly(tool_name):
    tools = {
        "mac_spoofing": mac_spoofing.main,
        "web_scraping": web_scraping.main,
        "port_scanner": fast_port_scanner.main,
        "file_transfer": file_transfer.main,
        "stress_tester": network_stress_tester.main,
        "wifi_deauther": wifi_deauther.main,
        "cookie_replay": cookie_replay.main,
        "stego_crypt": stego_crypt.main,
        "file_email": file_finder.main,
    }

    tool_func = tools.get(tool_name)
    if tool_func:
        print_banner()
        print(f"Running tool: {tool_name}\n")
        tool_func()
    else:
        print(f"Unknown tool: {tool_name}")
        print("Use --help to see available options.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SH9L7 Hacking Toolkit")
    parser.add_argument(
        "--tool",
        help="Run a specific tool directly by name",
        choices=[
            "mac_spoofing", "web_scraping", "port_scanner",
            "file_transfer", "stress_tester", "wifi_deauther",
            "cookie_replay", "stego_crypt","file_email"
        ]
    )
    args = parser.parse_args()

    if args.tool:
        run_tool_directly(args.tool)
    else:
        main()
