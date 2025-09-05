# -*- coding: utf-8 -*-
# ZNQ-Loader.py
import sys, urllib.request, types

RAW = "https://raw.githubusercontent.com/vanquannguyen77-creator/ZNQ-Tool-Release/main/remote/payload.py"

def main():
    try:
        with urllib.request.urlopen(RAW, timeout=30) as r:
            code = r.read().decode("utf-8", "ignore")
    except Exception as e:
        print("[x] Không tải được payload:", e)
        sys.exit(1)

    # Tạo module __main__ riêng cho payload
    payload_mod = types.ModuleType("__main__")
    payload_mod.__file__ = "payload_remote.py"
    payload_mod.__package__ = None

    # Hoán đổi __main__ tạm thời để payload thấy đúng namespace
    old_main = sys.modules.get("__main__")
    sys.modules["__main__"] = payload_mod
    try:
        exec(compile(code, payload_mod.__file__, "exec"), payload_mod.__dict__)
    finally:
        # trả lại module __main__ gốc (loader)
        if old_main is not None:
            sys.modules["__main__"] = old_main

if __name__ == "__main__":
    main()
