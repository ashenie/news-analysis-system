spark-submit d:\code\shoplast\kafka_to_postgresql.py

# 1. 启动 Kafka（如果没启动）
.\bin\windows\kafka-server-start.bat .\config\kafka_server.properties

# 2. 创建 topic（一次性）
.\bin\windows\kafka-topics.bat --create --topic click-topic --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1

# 3. 启动 Flume
flume-ng agent -n agent -f D:/flume/conf/flume_kafka.conf -Dflume.root.logger=INFO,console

# 4. 运行 Python 脚本（生成模拟日志）
python clickLogGenerate.py

flume-ng.cmd  agent -conf ../conf  -conf-file ../conf/flume_kafka.conf  -name a1 -property flume.root.logger=INFO,console

.\bin\flume-ng  agent -conf ./conf --conf-file ./conf/flume_kafka.conf  -name a1 -property flume.root.logger=INFO,console
.\bin\flume-ng.cmd  agent -conf ./conf --conf-file ./conf/example.conf  -name a1 -property flume.root.logger=INFO,console

cd /d D:\Microsoft\zookeeperflume\apache-flume-1.11.0-bin

cd /d D:\kafka

#生产者
.\bin\windows\kafka-topics.bat --create --topic test-topic --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1

#消费者
.\bin\windows\kafka-console-consumer.bat --topic click-topic --from-beginning --bootstrap-server localhost:9092

cd /d/Microsoft/zookeeperflume/apache-flume-1.11.0-bin/bin

 flume-ng.cmd  agent -conf ../conf  -conf-file ../conf/example.conf  -name a1  -property flume.root.logger=INFO,console


spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 --jars D:/Microsoft/postgresql-42.7.7.jar d:/code/shoplast/kafka_to_postgresql.py

spark-submit d:\code\shoplast\kafka_to_postgresql.py