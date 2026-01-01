# 🚀 DocETL Quick Reference Card

## ⚡ Essential Commands
```bash
# Install
pip install docetl==0.2.6

# Verify
python -c "import docetl; print('✅ Ready')"
```

## 🔧 Minimum Working Config
```python
config = {
    "default_model": "gpt-4o-mini",
    "datasets": {
        "data": {"type": "file", "path": "data.json"}
    },
    "operations": [{
        "name": "extract",
        "type": "extract",
        "document_keys": ["text"],  # 🔴 REQUIRED
        "prompt": "Extract from: {{ input.text }}",
        "output": {"schema": {"result": "string"}}
    }],
    "pipeline": {
        "steps": [{"name": "process", "input": "data", "operations": ["extract"]}],
        "output": {"type": "file", "path": "output.json"}
    }
}
```

## 🚨 Critical Requirements
- ✅ `document_keys` for extract operations
- ✅ `pipeline.output.path` for file output
- ✅ `datasets.path` for file datasets
- ✅ OpenAI API key in environment

## 🐛 Common Errors & Fixes
| Error | Fix |
|-------|-----|
| `document_keys required` | Add `"document_keys": ["text"]` to extract ops |
| `No output path` | Add `"output": {"type": "file", "path": "out.json"}` |
| `KeyError: 'path'` | Ensure datasets have `"path": "file.json"` |
| `No OpenAI API key` | `export OPENAI_API_KEY="your-key"` |

## 📊 Performance Tips
- Use `gpt-4o-mini` for cost efficiency
- Implement content-based caching
- Process documents in batches
- Clean up temporary files

## 🔍 Debug Commands
```python
# Syntax check
runner = DSLRunner(config)
runner.syntax_check()

# Enable logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📞 Emergency
- **Production code**: `src/document_processor.py`
- **Test examples**: `test_docetl_direct.py`
- **Full guide**: `docetl_howto.md`