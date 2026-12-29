from boto3_utilities import AWSutils

show_buckets = AWSutils("s3")
show_buckets.show_buckets()