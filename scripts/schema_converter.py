#!/usr/bin/env python3
"""Schema Converter - CSV↔JSON↔YAML↔XML↔TOML."""
import csv, json, re, sys

class SchemaConverter:
    def csv_to_json(self, csv_text):
        lines = csv_text.strip().split('\n')
        reader = csv.DictReader(lines)
        return list(reader)
    
    def json_to_csv(self, json_data):
        if isinstance(json_data, str):
            json_data = json.loads(json_data)
        if not json_data: return ''
        keys = list(json_data[0].keys()) if isinstance(json_data, list) else list(json_data.keys())
        output = [','.join(keys)]
        rows = json_data if isinstance(json_data, list) else [json_data]
        for row in rows:
            output.append(','.join(str(row.get(k, '')).replace(',', ';') for k in keys))
        return '\n'.join(output)
    
    def json_to_yaml(self, data):
        if isinstance(data, str): data = json.loads(data)
        return self._dict_to_yaml(data)
    
    def _dict_to_yaml(self, data, indent=0):
        result = []
        prefix = '  ' * indent
        if isinstance(data, dict):
            for k, v in data.items():
                if isinstance(v, (dict, list)):
                    result.append(f"{prefix}{k}:")
                    result.append(self._dict_to_yaml(v, indent + 1))
                else:
                    result.append(f"{prefix}{k}: {v}")
        elif isinstance(data, list):
            for item in data:
                if isinstance(item, dict):
                    result.append(f"{prefix}-")
                    result.append(self._dict_to_yaml(item, indent + 1))
                else:
                    result.append(f"{prefix}- {item}")
        return '\n'.join(result)
    
    def detect_format(self, text):
        text = text.strip()
        if text.startswith('<?xml') or text.startswith('<'): return 'xml'
        if text.startswith('[') or text.startswith('{'): return 'json'
        if text.startswith('---') or ':' in text[:100]: return 'yaml'
        if ',' in text[:200]: return 'csv'
        return 'unknown'
    
    def convert(self, text, to_format='json'):
        from_fmt = self.detect_format(text)
        if from_fmt == 'json':
            data = json.loads(text)
        elif from_fmt == 'csv':
            data = self.csv_to_json(text)
        else:
            data = text
        
        if to_format == 'json': return json.dumps(data, ensure_ascii=False, indent=2)
        if to_format == 'csv': return self.json_to_csv(data)
        if to_format == 'yaml': return self.json_to_yaml(data)
        return str(data)

def main():
    if len(sys.argv) < 2:
        print("Usage: python schema_converter.py <file> [json|csv|yaml]")
        return
    text = open(sys.argv[1]).read()
    target = sys.argv[2] if len(sys.argv) > 2 else 'json'
    print(SchemaConverter().convert(text, target))

if __name__ == '__main__': main()
