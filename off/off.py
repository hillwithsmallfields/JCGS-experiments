#!/usr/bin/env python3

"""Open Food Facts information fetcher."""

import json
import sys

import openfoodfacts

api = openfoodfacts.API("JCGS-experiments")

def off(code):
    info = api.product.get(code, fields=['code', 'product_name', 'generic_name', 'categories', 'allergens', 'nutriments', 'nutrition'])
    nutriments = info['nutriments']
    return {
        'code': info['code'],
        'name': info['product_name'],
        'generic_name': info['generic_name'],
        'categories': info['categories'],
        'allergens': info['allergens'],
        'nutrition': {key: str(value)+nutriments[unit_key]
                      for key, value in nutriments.items()
                      if (key.endswith('_100g')
                          and (unit_key := key.removesuffix('_100g')+'_unit') in nutriments)},
        'nutrition_summary': info['nutrition_data'],
    } if info else None

papi = openfoodfacts.API("JCGS-experiments", flavor=openfoodfacts.Flavor.opf)

PRODUCT_FIELDS = ['code', 'product_name', 'categories', 'generic_name', 'brands']

def opf(code):
    return api.product.get(code, fields=PRODUCT_FIELDS)

if __name__ == "__main__":
    sys.stdout.write(json.dumps(off(sys.argv[1]), indent=4) + "\n")
    sys.stdout.write(json.dumps(opf(sys.argv[1]), indent=4) + "\n")
