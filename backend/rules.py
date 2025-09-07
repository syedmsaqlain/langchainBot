import re
from nltk.corpus import wordnet

# Map of rules → response
rules = {
    "hours": "We are open from 9 AM to 6 PM, Monday to Saturday.",
    "location": "We are located in Islamabad, Blue Area, 2nd Floor Plaza.",
    "price": "Our pricing starts from PKR 5,000 depending on the package.",
    "refund": "Refunds can be requested within 7 days of purchase."
}

# Custom synonyms (things WordNet often misses)
custom_synonyms = {
    "hours": {"timings", "opening", "closing", "schedule","time"},
    "location": {"place", "address", "situated", "where"},
    "price": {"cost", "charges", "fees", "pricing", "packages"},
    "refund": {"return", "money_back", "reimbursement"},
}

def get_synonyms(word: str):
    """Return a set of synonyms using WordNet + custom dictionary."""
    synonyms = set(custom_synonyms.get(word, []))
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name().lower())
    synonyms.add(word)  # include original keyword
    return synonyms

def check_rules(question: str):
    q = question.lower()

    for keyword, response in rules.items():
        synonyms = get_synonyms(keyword)

        for word in synonyms:
            if re.search(rf"\b{word}\b", q):
                return response

    return None



#import re

#def check_rules(question: str):
 #   q = question.lower()
  #  if re.search(r"hours|opening|closing", q):
   #     return "We are open from 9 AM to 6 PM, Monday to Saturday."
    #if re.search(r"location|where", q):
     #   return "We are located in Islamabad, Blue Area, 2nd Floor Plaza."
    #if re.search(r"price|cost|charges|pricing|packages", q):
     #   return "Our pricing starts from PKR 5,000 depending on the package."
    #if re.search(r"refund|return", q):
     #   return "Refunds can be requested within 7 days of purchase."
    #return None
