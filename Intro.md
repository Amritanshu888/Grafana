## Grafana
- Here we will be able to track metrics, logs, profiles and along with that u can visualize & monitor almost anything.

- Now let us suppose that u have implemented a complete end to end ml/data science project
- Where does Grafana comes into usage ??
- We know life cycle of a data science project , from data ingestion to data transformation to model trainer, model evaluation,
and once the model is specifically deployed ---> Now once the deployment is done like in a cloud like : AWS Platform and after the deployment we are able to do the inferencing -> Inferencing means we are able to use the API, and with that we are able to do the prediction for our new data.
- When we are doing the inferencing we need to track all our outputs, so lets say if my new data specifically comes over here and my model is making some prediction over here, so for this particular prediction that my model is making , this output also needs to be stored in some kind of datasource, here also we are saving the output in some kind of datasource.

- What can be this particular Data Source ??
- For eg. i want to store this particular data in MongoDB, MySQL or PostgresSQL , and it can be any kind of data source over here, the data that is stored in these particular database and if we want to monitor it(monitor the results/outputs) -> It is a good idea that we take these results and create a visualization dashboard, in this particular dashboard let's say i will be getting some kind of graphs, bar chart, numbers that is basically getting displayed, pie chart and different different graphs that i may have over here.
- This entire results if we want to display one way is i can write the python script and create all these kinds of graphs, but what if i replace this work entirely by a MLops tool bcoz my MLops tool should be automatically be able to probably take the data from this datasource and display all the graphs that is probably required, we just do some kind of configuration and this process is entirely automated bcoz as soon as any data source gets updated automatically the data will also get updated over here and that is what Grafana is doing.
- In Grafana it also supports one more very good data source that is probably called Prometheus.
- Now in our example : We will do it by one datasource(can be anything like MongoDB, Prometheus, MySQL)
- We will try to create the PostgresSQL in the AWS and then what we will do is that : We will write some script of code which will be doing some kind of prediction and storing the info in the Postgres SQL and the data that is basically getting stored we will try to connect it with the Grafana Dashboard and we will try to populate the data.

- Best thing in Grafana ??
- We can also create rules, if the rule is true we can trigger a specific rule and based on that particular rule we can display the data.
- It is just like a visualization Mlops tools which is used in the monitoring stage, bcoz after seeing this particular graph stakeholder will come to a conclusion like when we probably need to retrain our model, whether the model is hallucinating, whether my ai model is hallucinating, when i probably need to make ensure that what kind of metrics i should focus on, all these metrics can also be tracked over here.
- When we are creating end to end Ml pipeline this(Grafana) can be very very handy.