"""
Password Generator
====================
Generate strong, secure passwords with customizable options.
Includes CLI mode and strength checker.
"""

import string
import secrets
import sys
import os


def generate_password(length=16, uppercase=True, lowercase=True, digits=True, symbols=True, exclude_ambiguous=False):
    """
    Generate a cryptographically secure random password.
    
    Args:
        length: Password length (default 16)
        uppercase: Include A-Z
        lowercase: Include a-z
        digits: Include 0-9
        symbols: Include !@#$%^&*
        exclude_ambiguous: Remove similar chars (0O, 1lI)
    
    Returns:
        Generated password string
    """
    chars = ""
    
    if uppercase:
        chars += string.ascii_uppercase
    if lowercase:
        chars += string.ascii_lowercase
    if digits:
        chars += string.digits
    if symbols:
        chars += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    
    if not chars:
        chars = string.ascii_letters + string.digits
    
    # Remove ambiguous characters if requested
    if exclude_ambiguous:
        ambiguous = "0O1lI|"
        chars = "".join(c for c in chars if c not in ambiguous)
    
    # Ensure at least one from each selected category
    password = []
    if uppercase:
        password.append(secrets.choice(string.ascii_uppercase))
    if lowercase:
        password.append(secrets.choice(string.ascii_lowercase))
    if digits:
        password.append(secrets.choice(string.digits))
    if symbols:
        password.append(secrets.choice("!@#$%^&*()-_=+"))
    
    # Fill remaining length
    remaining = length - len(password)
    password.extend(secrets.choice(chars) for _ in range(remaining))
    
    # Shuffle
    password_list = list(password)
    secrets.SystemRandom().shuffle(password_list)
    
    return "".join(password_list)


def generate_passphrase(words=4, separator="-"):
    """Generate a memorable passphrase (e.g., correct-horse-battery-staple)."""
    wordlist = [
        "alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "guitar",
        "hotel", "india", "juliet", "kilo", "lima", "metro", "november",
        "oscar", "papa", "queen", "romeo", "sierra", "tango", "ultra",
        "victor", "whiskey", "xray", "yankee", "zulu", "apple", "banana",
        "cherry", "dragon", "eagle", "falcon", "galaxy", "hammer", "island",
        "jungle", "knight", "lemon", "mango", "ninja", "ocean", "planet",
        "quest", "rocket", "storm", "tiger", "umbrella", "violet", "wizard",
        "xenon", "yellow", "zebra", "anchor", "blazer", "cipher", "dagger",
        "ember", "frost", "ghost", "harbor", "ivory", "jasper", "karma",
        "lotus", "marble", "nebula", "onyx", "phoenix", "quartz", "raven",
        "shadow", "thunder", "unity", "vortex", "willow", "crystal", "zenith",
    ]
    
    selected = [secrets.choice(wordlist) for _ in range(words)]
    # Add a random number for extra security
    number = secrets.randbelow(100)
    selected.append(str(number))
    
    return separator.join(selected)


def generate_pin(length=6):
    """Generate a numeric PIN."""
    return "".join(secrets.choice(string.digits) for _ in range(length))


def check_strength(password):
    """
    Check password strength.
    Returns: score (0-5), feedback string
    """
    score = 0
    feedback = []
    
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Too short (min 8)")
    
    if len(password) >= 12:
        score += 1
    
    if len(password) >= 16:
        score += 1
    
    if any(c in string.ascii_uppercase for c in password):
        score += 0.5
    else:
        feedback.append("Add uppercase letters")
    
    if any(c in string.ascii_lowercase for c in password):
        score += 0.5
    else:
        feedback.append("Add lowercase letters")
    
    if any(c in string.digits for c in password):
        score += 0.5
    else:
        feedback.append("Add numbers")
    
    if any(c in string.punctuation for c in password):
        score += 0.5
    else:
        feedback.append("Add symbols")
    
    # Strength labels
    if score >= 5:
        label = "🟢 VERY STRONG"
    elif score >= 4:
        label = "🟢 STRONG"
    elif score >= 3:
        label = "🟡 MEDIUM"
    elif score >= 2:
        label = "🟠 WEAK"
    else:
        label = "🔴 VERY WEAK"
    
    return score, label, feedback


def display_password(password, label="Password"):
    """Display generated password with strength info."""
    score, strength, feedback = check_strength(password)
    
    print(f"\n  {'='*50}")
    print(f"  🔐 {label}:")
    print(f"  {'='*50}")
    print(f"\n  {password}\n")
    print(f"  📏 Length: {len(password)}")
    print(f"  💪 Strength: {strength}")
    if feedback:
        print(f"  💡 Tips: {', '.join(feedback)}")
    print(f"  {'='*50}")


def interactive_mode():
    """Run interactive password generator."""
    while True:
        print("""
    ╔══════════════════════════════════════════╗
    ║                                          ║
    ║   🔐 Password Generator                 ║
    ║   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
    ║                                          ║
    ║   [1] Random Password (default)          ║
    ║   [2] Custom Password (set options)      ║
    ║   [3] Passphrase (memorable)             ║
    ║   [4] PIN (numeric)                      ║
    ║   [5] Bulk Generate (multiple)           ║
    ║   [6] Check Password Strength            ║
    ║   [7] Exit                               ║
    ║                                          ║
    ╚══════════════════════════════════════════╝
        """)
        
        choice = input("  Select [1-7]: ").strip()
        
        if choice == "1":
            pwd = generate_password(16)
            display_password(pwd)
        
        elif choice == "2":
            print("\n  Custom options:")
            length = input("  Length (default 16): ").strip()
            length = int(length) if length.isdigit() else 16
            
            upper = input("  Include uppercase? [Y/n]: ").strip().lower() != "n"
            lower = input("  Include lowercase? [Y/n]: ").strip().lower() != "n"
            nums = input("  Include numbers? [Y/n]: ").strip().lower() != "n"
            syms = input("  Include symbols? [Y/n]: ").strip().lower() != "n"
            
            pwd = generate_password(length, upper, lower, nums, syms)
            display_password(pwd, "Custom Password")
        
        elif choice == "3":
            words = input("  Number of words (default 4): ").strip()
            words = int(words) if words.isdigit() else 4
            sep = input("  Separator (default -): ").strip() or "-"
            
            phrase = generate_passphrase(words, sep)
            display_password(phrase, "Passphrase")
        
        elif choice == "4":
            length = input("  PIN length (default 6): ").strip()
            length = int(length) if length.isdigit() else 6
            
            pin = generate_pin(length)
            display_password(pin, "PIN")
        
        elif choice == "5":
            count = input("  How many? (default 5): ").strip()
            count = int(count) if count.isdigit() else 5
            length = input("  Length (default 16): ").strip()
            length = int(length) if length.isdigit() else 16
            
            print(f"\n  {'='*50}")
            print(f"  🔐 Generated {count} passwords:")
            print(f"  {'='*50}\n")
            for i in range(count):
                pwd = generate_password(length)
                print(f"  {i+1}. {pwd}")
            print(f"\n  {'='*50}")
        
        elif choice == "6":
            pwd = input("\n  Enter password to check: ").strip()
            if pwd:
                display_password(pwd, "Strength Check")
        
        elif choice == "7":
            print("\n  👋 Goodbye!")
            break
        
        input("\n  Press Enter to continue...")


def main():
    if len(sys.argv) > 1:
        # CLI mode: python main.py [length]
        length = int(sys.argv[1]) if sys.argv[1].isdigit() else 16
        pwd = generate_password(length)
        print(pwd)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
