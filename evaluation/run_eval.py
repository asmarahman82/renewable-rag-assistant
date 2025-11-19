from retrieval_eval import recall_at_k, precision_at_k, compute_ndcg

def evaluate_retriever(ground_truth, retrieved):
    return {
        "recall@5": recall_at_k(ground_truth, retrieved, k=5),
        "precision@5": precision_at_k(ground_truth, retrieved, k=5),
        "ndcg": compute_ndcg(ground_truth, retrieved)
    }

if __name__ == "__main__":
    # Demo values — replace with real doc IDs
    gt = ["doc_1", "doc_3"]
    ret = ["doc_1", "doc_5", "doc_2", "doc_3", "doc_6"]

    print(evaluate_retriever(gt, ret))
