from fetch import *
from config import *
from parse import *

response_lulu = make_requests("GET",lulu_url)
if response_lulu["status"] == 200:
    parse_lulu(response_lulu["body"])

response_bonker = make_requests("GET",bonker_url)
if response_bonker["status"] == 200:
    parse_bonker(response_bonker["body"])

response_only = make_requests("GET",only_url)
if response_only["status"] == 200:
    parse_only(response_only["body"])

