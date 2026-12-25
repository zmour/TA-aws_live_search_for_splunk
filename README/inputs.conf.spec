[aws_live_search_inventory://<name>]
account = Account to use for this input.
index = (Default: default)
interval = Time between two polls, in seconds. (Default: 300)
lookback_hours = History collected by the first poll only. (Default: 24)
resource_types = With commas (Default: AWS::EC2::Instance,AWS::S3::Bucket,AWS::IAM::Role,AWS::Lambda::Function,AWS::RDS::DBInstance)
python.required = 3.9, 3.13
* For Python scripts only, selects which Python version to use.
* Set to "3.9" to use the Python 3.9 version.
* Set to "3.13" to use the Python 3.13 version.
* Optional.
* Default: not set
