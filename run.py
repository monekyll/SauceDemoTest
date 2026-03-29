#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
不用记 pytest 命令时，可以在项目根目录双击/运行：

    python run.py

想加参数就和 pytest 一样跟在后面，例如：

    python run.py -v
"""

import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent


def main():
    # 告诉 pytest：去 testcases 文件夹里找测试
    args = [str(ROOT / "testcases")]
    args.extend(sys.argv[1:])
    return pytest.main(args)


if __name__ == "__main__":
    raise SystemExit(main())
