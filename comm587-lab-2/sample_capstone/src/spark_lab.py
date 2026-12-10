"""Local Spark teaching exercise. Requires PySpark and Java; not executed in authoring environment."""
from pathlib import Path
import os
from pyspark.sql import SparkSession, functions as F, types as T
ROOT=Path(__file__).resolve().parents[1]
os.environ.setdefault('SPARK_LOCAL_IP','127.0.0.1')
spark=SparkSession.builder.master('local[2]').appName('COMM587 teaching prototype').getOrCreate()
try:
    schema=T.StructType([T.StructField('id',T.IntegerType()),T.StructField('arm',T.StringType()),T.StructField('converted',T.IntegerType())])
    df=spark.read.option('header',True).schema(schema).csv(str(ROOT/'data/synthetic_message_test.csv'))
    assert df.count()==2400 and df.select('id').distinct().count()==2400
    assert df.filter(F.col('id').isNull()|F.col('arm').isNull()|F.col('converted').isNull()|(~F.col('converted').isin(0,1))|(~F.col('arm').isin('control','plain_language'))).count()==0
    df.createOrReplaceTempView('experiment')
    grouped=spark.sql('SELECT arm, COUNT(*) AS n, SUM(converted) AS successes, AVG(converted) AS rate FROM experiment GROUP BY arm ORDER BY arm')
    grouped.show(); grouped.explain(); rows=grouped.collect()
    assert [(r.arm,r.n,r.successes) for r in rows]==[('control',1200,292),('plain_language',1200,359)]
    api=df.groupBy('arm').agg(F.count('*').alias('n'),F.sum('converted').alias('successes'),F.avg('converted').alias('rate')).orderBy('arm').collect()
    assert [(r.arm,r.n,r.successes) for r in api]==[(r.arm,r.n,r.successes) for r in rows]
    df.repartition(4,'id').write.mode('overwrite').parquet(str(ROOT/'outputs/spark_experiment_parquet'))
    reread=spark.read.parquet(str(ROOT/'outputs/spark_experiment_parquet'))
    assert reread.count()==2400 and reread.select('id').distinct().count()==2400
    assert [(r.arm,r.successes) for r in reread.groupBy('arm').agg(F.sum('converted').alias('successes')).orderBy('arm').collect()]==[('control',292),('plain_language',359)]
    print('Spark aggregation matches reference counts. Local demonstration only.')
finally:
    spark.stop()
