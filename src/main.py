# Databricks notebook source
df = spark.range(5).withColumnRenamed("id", "number")
df.show()
print("CI/CD demo job ran successfully - v2")