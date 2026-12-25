"""| awslive account=<name> resource=AWS::EC2::Instance: reads AWS at search time."""
import json
import sys

import import_declare_test  # noqa: F401  adds the lib folder of the add-on to the path
import live_core as core
import ta_core
import ta_glue
from solnlib import conf_manager
from splunklib.searchcommands import Configuration, GeneratingCommand, Option, dispatch, validators


@Configuration(type="events", distributed=False)
class Live(GeneratingCommand):
    """
    ##Syntax
    awslive account=<string> (resource=<string> | log_group=<string> [filter=<string>]) [region=<string>] [limit=<int>]
    ##Description
    Lists the resources of an AWS account, or reads a CloudWatch log group, without indexing. Read only.
    """

    account = Option(require=True)
    resource = Option(require=False)
    log_group = Option(require=False)
    filter = Option(require=False)
    region = Option(require=False)
    limit = Option(require=False, default=5000, validate=validators.Integer(1, 100000))

    def _open(self):
        key = self.metadata.searchinfo.session_key
        settings = conf_manager.ConfManager(key, ta_glue.ADDON, realm="__REST_CREDENTIAL__#%s#configs/conf-%s" % (ta_glue.ADDON, ta_glue.SETTINGS_CONF)).get_conf(ta_glue.SETTINGS_CONF, refresh=True)
        account = ta_glue._conf(key, ta_glue.ACCOUNT_CONF).get(self.account)
        return account, ta_core.Http(proxies=ta_glue.build_proxies(ta_glue._stanza(settings, "proxy")), retries=2)

    def generate(self):
        try:
            account, http = self._open()
        except Exception as exc:
            self.error_exit(exc, "%s: check the account name and your rights" % type(exc).__name__)
        info = self.metadata.searchinfo
        when = (float(info.earliest_time or 0), float(info.latest_time or 0))
        try:
            for row in core.rows(account, http, self, when):
                row.setdefault("source", "awslive:" + self.account)
                yield self.gen_record(**row)
        except ta_core.ApiError as exc:
            self.error_exit(exc, str(exc)[:400].replace("{", "(").replace("}", ")"))  # the Splunk library formats this text


if __name__ == "__main__":
    dispatch(Live, sys.argv, sys.stdin, sys.stdout, __name__)
