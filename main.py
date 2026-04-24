import argparse
from password_checker import check_password

parser = argparse.ArgumentParser(description="Password Analyzer")
parser.add_argument("password", help="Password to check")

args = parser.parse_args()

result = check_password(args.password)
print(result)