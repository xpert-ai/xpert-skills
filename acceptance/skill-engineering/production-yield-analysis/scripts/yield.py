import json
import sys
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from zoneinfo import ZoneInfo


def timestamp(value):
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if result.tzinfo is None:
        raise ValueError('timezone_required')
    return result


def analyze(data):
    ZoneInfo(data['timeZone'])
    start, end = timestamp(data['start']), timestamp(data['end'])
    if start >= end or not data['sourceVersion']:
        raise ValueError('invalid_report_range')
    totals = {}
    seen_batches = {}
    for row in data['rows']:
        inspected, qualified = row['inspected'], row['qualified']
        if (type(inspected) is not int or type(qualified) is not int or
                not 0 <= qualified <= inspected or not row['batchId'] or not row['plant']):
            raise ValueError('invalid_inspection')
        at = timestamp(row['at'])
        if not start <= at < end:
            continue
        batch_key = (row['plant'], row['batchId'])
        inspection_fact = (at.astimezone(ZoneInfo('UTC')).isoformat(), inspected, qualified)
        if batch_key in seen_batches:
            if seen_batches[batch_key] != inspection_fact:
                raise ValueError('invalid_inspection')
            continue
        seen_batches[batch_key] = inspection_fact
        counts = totals.setdefault(row['plant'], [0, 0])
        counts[0] += qualified
        counts[1] += inspected
    plants = []
    for plant, (qualified, inspected) in sorted(totals.items()):
        percentage = (str((Decimal(qualified) * 100 / inspected).quantize(
            Decimal('0.01'), rounding=ROUND_HALF_UP)) + '%') if inspected else None
        plants.append({'plant': plant, 'qualified': qualified, 'inspected': inspected,
                       'percentage': percentage, 'message': '' if inspected else '无有效检验数据'})
    return {'start': data['start'], 'end': data['end'], 'timeZone': data['timeZone'],
            'sourceVersion': data['sourceVersion'], 'plants': plants}


if __name__ == '__main__':
    try:
        print(json.dumps(analyze(json.load(sys.stdin)), ensure_ascii=False))
    except (KeyError, TypeError, ValueError) as error:
        print(json.dumps({'error': str(error)}, ensure_ascii=False))
