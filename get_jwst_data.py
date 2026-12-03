# import sys
# import os
# import time
# import re
# import json

# import requests
# from urllib.parse import quote as urlencode

# from astropy.table import Table
# import numpy as np

# import pprint
# pp = pprint.PrettyPrinter(indent=4)

from astroquery.mast import Observations
import sys

def get_data_files(proposal_id_number):
    obs_table = Observations.query_criteria(proposal_id=proposal_id_number, obs_collection='JWST',
                                        instrument_name=['NIRCAM/IMAGE'])

    data_products = Observations.get_product_list(obs_table)

    filtered = Observations.filter_products(data_products, productSubGroupDescription=['UNCAL'])

    return Observations.download_products(filtered)

if __name__ == "__main__":
    proposal_id_number = sys.argv[1]
    get_data_files(proposal_id_number)
