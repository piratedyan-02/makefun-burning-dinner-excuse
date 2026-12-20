import os

TEXT = "Dinner didn't burn — I used the smoke alarm as a timer, then argued with a recipe that swore 'simmer gently' meant walk away."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if os.path.isdir(out_dir):
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
else:
    print(TEXT)
