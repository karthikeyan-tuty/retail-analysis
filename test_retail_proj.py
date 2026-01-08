from lib.dataReader import read_customers
from lib.dataReader import read_orders
from lib.dataManipulation import filter_closed_orders,count_orders_state
from lib.configReader import get_app_config
import pytest

@pytest.mark.transformation
def test_read_customers(spark):
    #spark=get_spark_session("LOCAL")
    count_customers=read_customers(spark,"LOCAL").count()
    assert count_customers==8

@pytest.mark.skip("work in progress")
def test_read_orders(spark):
    #spark=get_spark_session("LOCAL")
    count_orders=read_orders(spark,"LOCAL").count()
    assert count_orders==10

@pytest.mark.transformation
def test_filtered_closed_orders(spark):
    #spark=get_spark_session("LOCAL")
    orders_df=read_orders(spark,"LOCAL")
    filtered_closed_orders_count=filter_closed_orders(orders_df).count()
    assert filtered_closed_orders_count==2

def test_app_config():
     config=get_app_config("LOCAL")
     assert config["orders.file.path"]=="data/orders.csv"


def test_count_orders_state(spark,expected_results):
    customers_df=read_customers(spark,"LOCAL")
    actual_result=count_orders_state(customers_df)
    assert actual_result.collect()==expected_results.collect() 
