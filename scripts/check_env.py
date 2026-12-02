import sys
print("Python:", sys.version.split()[0])

import torch
print("torch:", torch.__version__, "| MPS:", torch.backends.mps.is_available())

import pymorphy3
morph = pymorphy3.MorphAnalyzer(lang="ru")
print("pymorphy3 'тваррииии' ->", morph.parse("тваррииии")[0].normal_form)

from toxiccheck import compat  # noqa: F401  # чинит inspect до импорта natasha
from natasha import Doc, Segmenter
doc = Doc("Есть на ютубе👍")
doc.segment(Segmenter())
print("natasha:", [t.text for t in doc.tokens])

import emoji
print("emoji:", emoji.demojize("👍", language="ru"))