import time
from datetime import datetime

# Get current time in seconds since epoch
seconds = time.time()

# Format with comma separator
formatted_seconds = f"{seconds:,.4f}"

# Format in scientific notation
scientific_notation = f"{seconds:.2e}"

# Get current date formatted
current_date = datetime.now().strftime("%b %d %Y")

print(f"Seconds since January 1, 1970: {formatted_seconds} or {scientific_notation} in scientific notation")
print(current_date)
