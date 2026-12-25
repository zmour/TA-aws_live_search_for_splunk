"""API description of this add-on, read by ta_core."""
ADDON = "TA-aws_live_search_for_splunk"
ROOT = "ta_aws_live_search_for_splunk"
STREAMS = {'aws_live_search_inventory': {'sourcetype': 'aws:live:inventory',
                               'spec': {'handler': 'aws_inventory',
                                        'url': 'cloudcontrolapi',
                                        'time': 'collected_at'}}}
