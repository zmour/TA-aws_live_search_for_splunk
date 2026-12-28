# AWS Live Search Add-on for Splunk

**Download:** [TA-aws_live_search_for_splunk-1.0.0.tgz](https://github.com/zmour/TA-aws_live_search_for_splunk/releases/latest)

Asks AWS from the Splunk search bar: any resource with Cloud Control, any CloudWatch log group. Nothing is indexed. An optional input keeps an inventory of your resources.

- Version: 1.0.0
- Author: Ali Zemour (ali.zemour@gmail.com)
- Works with: Splunk Cloud Platform, Splunk Enterprise 9.x and 10.x, Splunk Enterprise Security
- CIM data models: none (reference data)

## Data collected

| Input | Source type | CIM |
|---|---|---|
| Inventory of resources | `aws:live:inventory` | - |

## Install

1. Install the add-on on the search heads. On Splunk Enterprise with a distributed setup, install it on the heavy forwarder that runs the inputs and on the indexers too.
2. Splunk Cloud: install it from the app browser, inputs run on the search head (Victoria Experience) or on the IDM (Classic Experience).

## Get access to the source

1. Create an IAM user with the managed policy ReadOnlyAccess, or a smaller policy: cloudformation:ListResources, cloudformation:GetResource, logs:FilterLogEvents, and the List and Describe actions of the services that you search.
2. Create the account, then search:

       | awslive account=prod resource=AWS::EC2::Instance | stats count by region InstanceType
       | awslive account=prod log_group=/aws/lambda/orders filter=ERROR

3. The names of the resource types are those of CloudFormation. A type that Cloud Control cannot list gives an error.
4. AWS charges the calls to CloudWatch Logs like any other client. Keep the time range short.
5. The roles admin, sc_admin and power can use the command. They also need the capability list_storage_passwords.

## Configure

1. Open the add-on, then **Configuration > Account > Add**. Secrets are encrypted by Splunk.
2. If your Splunk server goes through a proxy, fill in **Configuration > Proxy**. Every call of the add-on uses it.
3. Open **Inputs > Create New Input**, choose the account, the index and the interval.

## Check

```
sourcetype IN ("aws:live:inventory") | stats count by sourcetype, event_class
```

Logs of the add-on: `index=_internal source=*ta-aws_live_search_for_splunk*`. Set the level to DEBUG in **Configuration > Logging** for details.

## How the collection works

- The position is kept in the KV store: a restart neither loses nor repeats events.
- HTTP 429 and 5xx answers are retried up to 5 times, with the delay asked by the service (Retry-After).
- If a poll fails half-way, the next one fills the gap. Delivery is at least once.
- Only https is allowed, and redirects are refused so that a credential never reaches another host.

## Third-party software

requests, urllib3, certifi, idna, charset-normalizer, PySocks, solnlib, splunktaucclib, splunk-sdk, defusedxml, sortedcontainers. Their licenses are in the `lib` folder.

Amazon Web Services is a trademark of its owner. This add-on is not affiliated with or endorsed by Amazon Web Services.

## License

Apache-2.0. Bundled libraries keep their own license.

## Release notes 1.0.1

- Fixed: the bundled Python libraries now work with both Python 3.9 and Python 3.13. Version 1.0.0 failed to start on Python 3.9.

## Screenshots

The values are samples.

![Inputs](.github/screenshots/1_inputs.png)

![New input](.github/screenshots/2_new_input.png)

![Account](.github/screenshots/3_account.png)

![New account](.github/screenshots/4_new_account.png)

![Proxy](.github/screenshots/5_proxy.png)
