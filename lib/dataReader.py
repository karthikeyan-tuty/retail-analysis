from lib import configReader

#defining cutomers schema
def get_customers_schema():
    schema="customer_id string,customer_name string,email string,city string,country string,signup_date date"
    return schema

#reading customers dataframe
def read_customers(spark,env):
    conf=configReader.get_app_config(env)
    customers_file_path=conf["customers.file.path"]
    return spark.read\
    .format("csv")\
    .option("header","true")\
    .schema(get_customers_schema())\
    .load(customers_file_path)

#defining orders schema
def get_orders_schema():
    schema="order_id string,customer_id string,order_date date,product string,quantity integer,unit_price integer,order_status string"
    return schema

#reading orders dataframe
def read_orders(spark,env):
    conf=configReader.get_app_config(env)
    orders_file_path=conf["orders.file.path"]
    return spark.read\
    .format("csv")\
    .option("header","true")\
    .schema(get_orders_schema())\
    .load(orders_file_path)