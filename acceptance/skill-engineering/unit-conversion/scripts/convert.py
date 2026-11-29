import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

try:
    value = Decimal(json.load(sys.stdin)['millimeters'])
    if not value.is_finite():
        raise ValueError('finite_value_required')
    print(json.dumps({'meters': str((value / 1000).quantize(Decimal('0.000001'), rounding=ROUND_HALF_UP))}))
except (KeyError, TypeError, ValueError, InvalidOperation):
    print(json.dumps({'error': 'invalid_millimeters'}))
