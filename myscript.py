import boto3

# Getting the S3 bucket list
s3_client = boto3.client('s3')
response = s3_client.list_buckets()

print("--------- S3 Buckets ---------")
# Print the bucket names
for bucket in response["Buckets"]:
    print(bucket["Name"])



################
# Getting EC2 instance details
print("\n--------- Regions ---------")
ec2_client = boto3.client('ec2')
response = ec2_client.describe_instances()


response = ec2_client.describe_regions()

for region in response['Regions']:
    print(region['RegionName'])


print("---------- End of Script ----------")