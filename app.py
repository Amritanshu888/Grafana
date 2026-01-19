#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import psycopg2
import random
from datetime import datetime
import time
import os
from faker import Faker
import pandas as pd

def run_rules(df):
    df['rules_triggered'] = None
    df['rules_explanation'] = None
    df['decision'] = None              ## Initially these all will be None

    if df['amount'][0] >= 100 and df['account_blacklisted'][0] == False and df['trans_type'][0] == 'Real_time_transaction':
        df['rules_triggered'] = 'Rule1'
        df['rules_explanation'] = 'User is trying to make a transaction of more than 100$'
        df['decision'] = 'Rejected'

    elif df['account_blacklisted'][0] == df['trans_type'][0] == 'Real_time_transaction':
        df['rules_triggered'] = 'Rule2'
        df['rules_explanation'] = 'It is a blacklisted Card'
        df['decision'] = 'Rejected'

    elif df['trans_type'][0] != 'Real_time_transaction':
        df['rules_triggered'] = 'No Rules Triggered'
        df['decision'] = 'Approved'

    else:
        df['rules_triggered'] = 'No Rules Triggered'

    dict_index = df.to_dict(orient='index') ## Converting this to entire dictionary index
    dict_single_row = dict_index[list(dict_index.keys())[0]] ## Getting dictionary single row out of all the values

    return dict_single_row


# In[ ]:


# Initialize the Faker library
fake = Faker()   ## Creating a fake dataset bcoz based on that particular transaction only this entire rule mentioned above has to be triggered

# Define the number of records you want to generate
num_records = 10

# List of merchant categories for random selection
merchant_categories = [
    "Retail", "Electronics", "Clothing", "Groceries", "Pharmacy",
    "Entertainment", "Dining", "Travel", "Utilities", "Healthcare"
]

# List of card types for random selection
card_types = {
    "visa": "visa",
    "mastercard": "mastercard"
} ## From these two it will be selecting

## Connecting to our PostgreSQL
host = "database-1.cdi4aagqwd3y.us-east-1.rds.amazonaws.com"  ## To know how we got this endpoint url, kindly read: Connecting_to_Postgres.md
port = 5432 # Default PostgreSQL port  After selecting the host i will be selecting the port as 5432
dbname = "postgres"
user = "postgres"
password = "postgres"   ## My dbname, username, password all will be postgres
# Retrieve database connection info from environment variables 
# DATABASE_URL = os.getenv('DATABASE_URL', 'postgres://postgres:postgres@postgres:5432/postgres')
# DATABASE_URL = 'postgresql://postgres:postgres@localhost:5432/postgres'
# Connect to PostgreSQL
conn = psycopg2.connect(   ## Once u have all these details u can use this function to connect
    host=host,
    port=port,
    dbname=dbname,
    user=user,
    password=password)

cur = conn.cursor()  ## Then we can start/get our cursor from that particular connection
## In short all my data will be going to this particular connection to this particular database that is postgres

# Create the banking_data table if it does not exist
create_table_query = """
CREATE TABLE IF NOT EXISTS banking_data (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMPTZ NOT NULL,
    uniq_id UUID NOT NULL,
    trans_type VARCHAR(50) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    amount_crr DECIMAL(10, 2) NOT NULL,
    account_holder_name VARCHAR(100) NOT NULL,
    card_presense VARCHAR(50) NOT NULL,
    merchant_category VARCHAR(50) NOT NULL,
    card_type VARCHAR(50) NOT NULL,
    card_id VARCHAR(20) NOT NULL,
    account_id UUID NOT NULL,
    account_blacklisted BOOLEAN NOT NULL,
    rules_triggered VARCHAR(100),
    rules_explanation VARCHAR(100),
    decision VARCHAR(100)

);
"""
cur.execute(create_table_query)
conn.commit()

# Function to generate a single record
def generate_record():
    card_type = random.choice(list(card_types.keys()))
    return {
        "uniq_id": [fake.uuid4()], ## This fake.uuid4() will generate a unique id
        "trans_type": [random.choice(["Real_time_transaction", "settlements", "dispute"])],
        "amount": [round(random.uniform(10.0, 1000.0), 2)],
        "amount_crr": [round(random.uniform(10.0, 1000.0), 2)],
        "account_holder_name": [fake.name()],
        "card_presense": [random.choice(["Present", "Not Present"])],
        "merchant_category": [random.choice(merchant_categories)],
        "card_type": [card_type],
        "card_id": [fake.credit_card_number(card_type=card_types[card_type])],
        "account_id": [fake.uuid4()],
        "account_blacklisted": [random.choice([True, False])]
    } ## We are generating some values over here

while True:   ## While this condition is true we have to continiously generate the records
    timestamp = datetime.utcnow()
    ## Whenever we are running this loop its generating one record
    for _ in range(num_records):
        temp = generate_record() ## Generating a record
        df = pd.DataFrame(temp) ## Once it generates a record then i have this pd.DataFrame of temp
        record = run_rules(df)  ## Then we are going to run this entire dataframe to this particular rules
        ## Then from this rules i m going to get 'dict_single_row' --> It is just going to check for all this particular conditions
        ## and then based on those conditions i will just go and execute my insert query : INSERT INTO banking_data --> and here we will be inserting all these data
        cur.execute("""
        INSERT INTO banking_data (timestamp, uniq_id, trans_type, amount, amount_crr, account_holder_name, card_presense, merchant_category, card_type, card_id, account_id, account_blacklisted, rules_triggered, rules_explanation, decision)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                    (timestamp, record['uniq_id'], record['trans_type'], record['amount'], record['amount_crr'],
                     record['account_holder_name'], record['card_presense'], record['merchant_category'],
                     record['card_type'], record['card_id'], record['account_id'], record['account_blacklisted'], record['rules_triggered'], record['rules_explanation'], record['decision']))
        conn.commit() ## Then we will commit it

    time.sleep(15) # Adjust the sleep duration as needed, here it's set to 15 seconds, sleep duration after each time it generates some record, keeping it less to 15 seconds so that it continiously generates my record and stores it in a table

## In short what i m doing is that : I have used this particular faker library, i m continiously generating some data just to give u a presence that some real time data is basially getting generated
## and automatically we are inserting all those informations in our Postgre SQL, but before that we are also running the entire run_rules on top of it and based on that whatever record values i m actually getting i m probably putting up all the information over there

cur.close()
conn.close()       


# ## Note: To check whether my records have been entered or not i will be using dbeaver.

# - Check how to use debeaver(done earlier)
# - Run the query : select * from banking_data
# 
# ## Steps:
# - Open Dbeaver, go to Database(on the top of navbar), select postgres(among multiple databases option available in dbeaver).
# - Click on next, then there u have to select connect by: Host, in the host enter ur host url(which we have got above from AWS), in port select 5432, enter the database name : postgres, in username and password also enter 'postgres'.
# - On bottom left click on "Test Connection" to test the connection, once the testing is done through dbeaver, once the testing is successful click on "Finish".
# - After u click on "Finish" ur database will be loaded over there.
# - Once its loaded go to SQL editor on the navbar top, click on it there will be option to open the 'SQL Script' click on it , the option will be like: 'Open SQL Script'.
# - Once its opened write the SQL query: select * from banking_data
# - Execute the query and u will be able to see all the inserted records in the postgres database.
# - U will be able to see that after every 15 seconds new records will be getting generated and inserted into the database.
# - This is just the fake data that is getting created. In decision u have "Approved", "Rejected" or "NULL".
# 
# 
# - U can pause the terminal getting executed above if u dont want more records to be getting generated.

# ## Grafana
# - Open Grafana(u will get ur grafana url once u sign up with it).
# - In the front page u will have multiple options, click on "Create a Dashboard".
# - In ur Grafana home page, there also u will have the option of Dashboard on the left sidebar, click on it and then ur dashboards page will get opened, on that page u have the option to create the new dashboard, click on it, choose an empty dashboard, its a three step process: 1. Connect 2. Configure 3. Visualize
# - While connecting : Choose the database which u have used, there will be multiple options among those options choose "Postgres SQL" which u have used. If u have configured with any other database u can probably select that.
# - Once u select Postgres SQL it will show u that : There are couple of ways to connect your PostgreSQL data. Choose one to get started.
# - The ways are: 1. Monitor the health and performance of PostgreSQL -> Collect and store health and performance data from PostgreSQL, Includes pre-built dashboards, alerts, and recording rules to help you monitor relevant metrics.      2. Visualize PostgreSQL data in Grafana Cloud  -> Retrieve and visualize data directly from POstgreSQL,    Collect dashboards, queries, and alerts without collecting or storing data in Grafana Cloud.
# - We will select the second option.
# - There we have to enter few details to configure our PostgreSQL connection.
# - In Data Source Name: enter "PostgreSQL"
# - Under Connection we now have: Host(Enter the copied endpoint which u got from AWS and mentioned above in host, after host u also have to write the port name like this -> :5432 with colon), Database Name(enter "postgres" same which we have), Username(same "postgres"), Password is also "postgres".
# - Under the details section we have Version let it be the same(9.3) 
# - Then click the button "Connect Data" ---> It will be connected to the database which we have created in Amazon RDS.
# - Once it will be connected, click on : Create a Dashboard
# - On the next page click on : Add Visualization(bcoz i need to import all my data from here), under Select data source select: PostgreSQL.
# - The next page is the Panel where ur Dashboard will be created.
# 
# - There if u go domn, under the Queries section u have two options Builder and Code, click on Code and run some query over here
# - select count(*) from banking_data where decision = "Rejected"   ---> This is Rejected Transaction Query, for which we had visualization type as "Stat".
# - Also on the right side bar we can Search for visualization plots, select "Stats" there
# - If i execute/run the query which i have written above: It will display 12 on the dashboard as there are 12 such records where the decision is rejected.
# - On the top right u have the option of "Back To Dashboard" , click on it and u will be on the Dashboard which will be showing 12, u will have panel title on the top left of ur dashboard.
# - Basically "Stats" have been added, to add more things on the nav bar top right corner there is a Add button through which u can add more visualizations, from there we add our another visualization, for this visualization also under Queries we have Data Source where we select PostgreSQL. We also have Run Query, under which we will select code and write our Approved Transaction Query : SELECT count(*) FROM banking_data where decision = 'Approved' LIMIT 50 and for this also Visualization Type will be "Stat" which we will select from the search bar on the right side bar. Then we will run the query.
# - Now this visualization is also added in our dashboard, we can see this by going back by clicking on "Back to dashboard" button.
# 
# - Now u have added these two visualizations into ur dashboard, now how to edit these, in each of these visualizations in dashboard on the top left we have 3 dots, click on it, then click on "Edit", then we will be able to see "Panel Options" below search options(from where we search for visualizations), in panel options under Title we by default have "Panel Title" we can change or edit it from there. Change it to approved, then on top we click on "Save Dashboard" and then go back to dashboard where we will be able to see the changes we made.
# - Similarily we can also edit the other visualization(which we have in our dashboard) header name. Change it to "Rejected".
# 
# 
# - Then again we add another visualization, the visualizations which we are adding are as follows:
# - 3. Total Approved amount:
# - SELECT sum(amount) from banking_data as Total_amount_approved where decision = 'Approved'   Visualization Type = Stat
# - Add the suitable panel title of ur choice
# 
# - 4. Rejected Transaction Amount:
# - SELECT sum(amount) from banking_data where decision = 'Rejected'                   Visualization Type = Stat
# - Add the suitable panel title of ur choice
# 
# - 5. Transaction Types:
# - SELECT trans_type, COUNT(*) FROM banking_data group by trans_type LIMIT 50         Visualization Type = Pie Chart
# - Select panel title to : Authorization
# 
# - 6. Rules Triggered:
# - select rules_triggered, Count(*) from banking_data where trans_type = 'Authorization' group by rules_triggered  
# - Visualization Type = Bar Chart
# 
# - 7. Blacklisted account Transactions
# - select account_id, count(*) as blacklisted_accounts from banking_data where account_blacklisted = True group by account_id
# - Visualization Type = Bar Chart
# 
# - U can also move multiple visualization plots in the dashboard. U can increase, decrease the length of the visualization plots.
# 
# - Once u complete all the plots : Click on Save Dashboard, give the title: Rules Trigger and then finally save it.
# - Now at any point of time u will be able to see ur Dashboards in the dashboard section from the Home Page.
# - Go to home, go to recents there u will see "Rules Trigger". Click on it ur Dashboard will appear.
# 
# - Once u keep executing the code and keep generating the new data, things will be changing, so refresh(Refresh buttom) it u will get the dashboard with the updated values.
# - This is live tracking.
