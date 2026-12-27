from db import collection

def retrieve(user_query,k=3):
    retrieve_result = collection.query(query_texts=[user_query],n_results=k,include=["documents",
                                                                                    "metadatas","distances"])
    return retrieve_result["documents"][0]
if __name__ == "__main__":
    print(retrieve("Can I get a refund on a sale item after 20 days?"))



