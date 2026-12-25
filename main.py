import os

ENTRY = """KindError sells kinder error messages for small shops' checkout pages.
The job: rewrite three errors so a shopper knows what happened and what to do next: "ERR_402", "Invalid input", "Session expired".
First work:
Payment did not go through. Check your card and try again.
Something in the form needs fixing. Look for the red field.
You were signed out for safety. Sign in again to continue.
Shift Lead, 71 out of 100: Clear, but none says whether the basket survived. A shopper who fears losing it leaves.
Work again:
Payment did not go through; your basket is saved. Check your card and try again.
One field needs fixing; your basket is saved. Look for the red field.
You were signed out for safety; your basket is saved. Sign in to continue.
Shift Lead, 93 out of 100: Every line now answers the fear first. That is the job done."""

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(ENTRY)
