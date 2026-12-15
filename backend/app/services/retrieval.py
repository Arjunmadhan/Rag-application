import re
from pathlib import Path
from threading import Lock

import numpy as np
from sentence_transformers import SentenceTransformer

from ..models import Passage

_model = None
_model_lock = Lock()


def embed(texts: list[str]) -> np.ndarray:
    global _model
    with _model_lock:
        if _model is None:
            cache = Path(__file__).resolve().parents[2] / ".cache"
            _model = SentenceTransformer(
                "sentence-transformers/all-MiniLM-L6-v2", device="cpu", cache_folder=str(cache)
            )
        return _model.encode(texts, normalize_embeddings=True, show_progress_bar=False)


def search(question: str, passages: list[Passage]) -> list[Passage]:
    if not passages:
        return []
    queries = [question]
    definition = re.fullmatch(r"what (?:is|are) (.+?)(?: used for)?\??", question, re.IGNORECASE)
    if definition:
        queries.append(definition[1])
    question_vectors = embed(queries)
    vectors = np.asarray([passage.embedding for passage in passages], dtype=np.float32)
    scores = (vectors @ question_vectors.T).max(axis=1)
    top_indices = np.argsort(-scores, kind="stable")[:12]
    return [passages[index] for index in top_indices if scores[index] >= 0.25]
