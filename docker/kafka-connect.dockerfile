FROM confluentinc/cp-kafka-connect:7.2.1

# installing s3 plug-in
RUN confluent-hub install --no-prompt confluentinc/kafka-connect-s3:latest