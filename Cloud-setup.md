## How to create a account in Grafana Labs ??
- Go to grafana.com and click on sign in(if u don't have grafana account register there with google)
- There by default a stack url will be provided, with ur username with .grafana.net, and the default region is US East there u just click on finish setup and then ur grafana lab will get setup.
- And here my main aim is to do monitoring entirely over here itself where u will be able to create dashboard itself.
- Ur grafana instance is loading which is going to take a certain amount of time


## Problem Statement: Transaction Detection using Rule(Only for credit cards)
- Field description
- Uniq_id - unique id of each transaction
- Trans_type - The type of transaction(Just taking 3 categories, in real world problem statement we have multiple types of transaction in the banking domain)

- Three categories which we are considering are:
- Dispute: a transaction reversal that occurs when a customer disputes a charge with their bank or credit card company
- Real_time_transaction: for this demo we are considering all the remaining transactions as real_time_transactions like you went to a grocery store and paying using your credit card.
- Settlements: The payer's bank debits the account, the payee's bank credits the account, and funds are transferred through the clearing house.

## In our Dataset we have this type of data
- Amount: the amount of transaction
- Amount_crr: currency of the transaction like INR, USD
- Account_holder_name: Name of the account holder
- Card_presence: while making the transaction card was present or not
- Merchant_category: which merchant the transaction was made like gambling, flight ticket, grocery store
- Card_type: which company is belongs to mastercard/visa
- Card_id: the last 4 digit of credit card is considered as card_id and banks used to generate a new card_id in every 6 months or in a year(the card_id will be same for many people but the remaining numbers will be different)
- Account_id: unique account_id for the customer
- Account_blacklisted: if account is black listed
- Rules_triggered: which rule got triggered from our rule based system
- Rules_explanation: explanation of the rule so that we can track why the rule got triggered
- Decision: whether or system has accepted or rejected the transaction

## Code Files
1. App.ipynb
2. Docker-compose.yml
3. requirements.txt