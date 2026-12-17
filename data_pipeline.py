from pyspark.sql import SparkSession


def get_spark(app_name="CountingOnes", num_machines=4):
    return (
        SparkSession.builder.master(f"local[{num_machines}]")
        .appName(app_name)
        .getOrCreate()
    )


def build_spark_rdd(spark, dataset, num_machines=4):
    indexed_bits = [(i, int(b)) for i, b in enumerate(dataset.bin)]
    return spark.sparkContext.parallelize(indexed_bits, numSlices=num_machines)
