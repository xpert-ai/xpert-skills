import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

try:
    value = Decimal(json.load(sys.stdin)['millimeters'])
    if not value.is_finite():
        raise ValueError('finite_value_required')
    meters = (value / 1000).quantize(Decimal('0.000001'), rounding=ROUND_HALF_UP)
    centimeters = (value / 10).quantize(Decimal('0.000001'), rounding=ROUND_HALF_UP)
    print(json.dumps({'meters': str(meters), 'centimeters': str(centimeters)}))
except (KeyError, TypeError, ValueError, InvalidOperation):
    print(json.dumps({'error': 'invalid_millimeters'}))
