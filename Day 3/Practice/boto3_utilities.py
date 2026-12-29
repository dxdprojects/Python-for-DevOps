import boto3

class AWSutils:
    def __init__(self, service):
        self.client = self.get_connection(service)

    def get_connection(self, service):
        client = boto3.client(service)
        return client

    def show_buckets(self):
        response = self.client.list_buckets()
        # for key, value in response.items():
        #     if key == "Buckets":
        #         print(response['Buckets'][0]["Name"])
        for bucket in response["Buckets"]:
            print(bucket["Name"])

    def create_buckets(self, s3_bucket_name):
        try:
            response = self.client.create_bucket(
                Bucket = s3_bucket_name,
                CreateBucketConfiguration={
                    'LocationConstraint': 'ap-south-1',
                },
            )
            print(f"S3 bucket {s3_bucket_name} was created successfully")
        except Exception as e:
            print(f"Error occured: {e}")

    def upload_files_to_s3(self):
        response = self.client.upload_file('./app.log', 'new-s3-bucket-for-testing-tws-python-for-devops-1', 'app.log')

    def show_ec2_regions(self):
        response = self.client.describe_regions()


# service = input("Enter the service name ")
# client = get_connection(service)
# # show_buckets(client)
# # show_ec2_regions(client)
# create_buckets(client, s3_bucket_name='new-s3-bucket-for-testing-tws-python-for-devops-1')

if __name__ == "__main__":

    list_s3 = AWSutils("s3")
    list_s3.show_buckets()