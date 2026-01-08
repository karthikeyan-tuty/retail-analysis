import pytest
from lib.utils import get_spark_session



@pytest.fixture
def spark(): 
    "creates spark"
    spark_session= get_spark_session("LOCAL")
    yield spark_session
    spark_session.stop()

@pytest.fixture
def expected_results(spark):
    "output results"
    schema="city string,count integer"
    #conf=configReader.get_app_config("LOCAL")
    return spark.read\
    .format("csv")\
    .option("header","true")\
    .schema(schema)\
    .load("data/TestResults/stateaggregation.csv")
