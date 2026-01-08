import sys
from lib import dataManipulation,dataReader,utils
from pyspark.sql.functions import * 
if __name__ =='__main__' :
    if len(sys.argv)<2:
        print("please specify the environment")
        sys.exit(-1)
    job_run_env=sys.argv[1]
    print("creating spark session")
    spark=utils.get_spark_session(job_run_env)
    print("created spark session")
    orders_df=dataReader.read_orders(spark,job_run_env)
    orders_filtered_df=dataManipulation.filter_closed_orders(orders_df)
    customers_df=dataReader.read_customers(spark,job_run_env)
    joined_df=dataManipulation.join_orders_customers(orders_filtered_df,customers_df)
    aggregation_results=dataManipulation.count_orders_state(customers_df)
    aggregation_results.show()
    print("end of main")