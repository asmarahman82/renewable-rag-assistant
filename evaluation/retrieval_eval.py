from sklearn.metrics import ndcg_score
import numpy as np

def recall_at_k(ground_truth, retrieved, k=5):
    return len(set(ground_truth).intersection(set(retrieved[:k]))) / len(ground_truth)

def precision_at_k(ground_truth, retrieved, k=5):
    return len(set(ground_truth).intersection(set(retrieved[:k]))) / k

def compute_ndcg(ground_truth, retrieved):
    relevance = [1 if doc in ground_truth else 0 for doc in retrieved]
    return ndcg_score([relevance], [relevance])
