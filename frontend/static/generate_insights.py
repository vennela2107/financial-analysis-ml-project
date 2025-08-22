import csv
import random

# Example pros and cons for demonstration (mock ML output)
sample_pros = [
    "Strong brand recognition",
    "Consistent revenue growth",
    "Global presence",
    "Diversified portfolio",
    "Innovative R&D",
    "Strong digital adoption",
    "Good dividend track record",
    "Robust financials"
]

sample_cons = [
    "Market volatility exposure",
    "High competition in sector",
    "Regulatory risks",
    "Dependence on foreign markets",
    "Operational inefficiencies",
    "High debt ratio",
    "Slower growth in core segments",
    "Price-to-earnings overvaluation"
]

# Read company list
with open('../data/company_list.csv', newline='', encoding='utf-8') as infile:
    reader = csv.DictReader(infile)
    companies = list(reader)

# Generate insights
with open('../data/company_insights.csv', 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    writer.writerow(['symbol', 'pros', 'cons'])
    for company in companies:
        pros = random.choice(sample_pros)
        cons = random.choice(sample_cons)
        writer.writerow([company['symbol'], pros, cons])

print("✅ company_insights.csv has been generated in data/")
