def is_valid_guests(count: int) -> bool:
  return 1 <= count <= 10

def is_valid_email(email: str) -> bool:
  parts = email.split("@")
  return len(parts) == 2 and "." in parts[1]
