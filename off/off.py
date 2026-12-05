#!/usr/bin/env python3

"""Open Food Facts information fetcher."""

import json
import sys

import openfoodfacts

api = openfoodfacts.API("JCGS-experiments")

def off(code):
    info = api.product.get(code, fields=['product_name', 'generic_name', 'categories', 'allergens', 'nutriments', 'nutrition'])
    nutriments = info['nutriments']
    return {
        'name': info['product_name'],
        'generic_name': info['generic_name'],
        'categories': info['categories'],
        'allergens': info['allergens'],
        'nutrition': {key: str(value)+nutriments[unit_key]
                      for key, value in nutriments.items()
                      if (key.endswith('_100g')
                          and (unit_key := key.removesuffix('_100g')+'_unit') in nutriments)},
        'nutrition_summary': info['nutrition_data'],
    } if off else None

if __name__ == "__main__":
    sys.stdout.write(json.dumps(off(sys.argv[1]), indent=4) + "\n")
