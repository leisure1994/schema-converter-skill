# Schema Converter Skill

CSV↔JSON↔YAML 一键互转 + 格式自动检测。

## 用法

```python
from scripts.schema_converter import SchemaConverter
c = SchemaConverter()
csv_data = c.convert(json_string, to_format='csv')
```

```bash
python scripts/schema_converter.py data.csv json
python scripts/schema_converter.py data.json csv
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
