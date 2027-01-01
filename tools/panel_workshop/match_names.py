import re
def bare(n):return re.sub(r"\s*[\(\[].*?[\)\]]","",n.split(" / ")[0]).strip() or n
