import os
text = "Simmer chicken wings, ginger, scallion 40min for broth; bowl: soy, sesame oil, chili crisp, black vinegar; ramen 90s; top 6-min egg, bok choy; torch chili oil till it crackles."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(text)
