"""Reads AWS at search time: resources with Cloud Control, logs with CloudWatch Logs. Read only."""
import json

import ta_core


def flat(value, prefix="", out=None):
    """{"a": {"b": 1}} gives {"a.b": 1}. A list of simple values becomes a multivalue field."""
    out = {} if out is None else out
    for k, v in value.items():
        name = prefix + k
        if isinstance(v, dict):
            flat(v, name + ".", out)
        elif isinstance(v, list):
            if any(isinstance(x, (dict, list)) for x in v):
                out[name] = json.dumps(v, ensure_ascii=False)
            else:
                out[name] = [text(x) for x in v if x is not None]
        elif v is not None:
            out[name] = text(v)
    return out


def text(v):
    return "true" if v is True else "false" if v is False else v if isinstance(v, str) else json.dumps(v)


def rows(account, http, cmd, when):
    if bool(cmd.resource) == bool(cmd.log_group):
        raise ta_core.ApiError("Give a resource type, or a log group, not both")
    regions = [r.strip() for r in (cmd.region or account.get("regions") or "us-east-1").split(",") if r.strip()]
    left = cmd.limit
    for region in regions:
        if cmd.resource:
            for rec in ta_core.aws_resources(account, http, region, cmd.resource, left):
                row = flat(rec["properties"])
                row.update({"region": region, "resource_type": cmd.resource, "identifier": rec["identifier"], "sourcetype": "aws:live:resource", "_raw": json.dumps(rec["properties"], ensure_ascii=False)})
                yield row
                left -= 1
        else:
            for rec in ta_core.aws_logs(account, http, region, cmd.log_group, cmd.filter or "", when[0], when[1], left):
                yield {"region": region, "log_group": cmd.log_group, "log_stream": rec["log_stream"], "sourcetype": "aws:live:log", "_time": (rec["time"] or 0) / 1000.0, "_raw": rec["message"]}
                left -= 1
        if left <= 0:
            return
