import torch

def k_means_clustering(points, k, initial_centroids, max_iterations) -> list[tuple[float, ...]]:
    """
    Perform k-means clustering on `points` into `k` clusters.
    points: tensor of shape (n_points, n_features)
    initial_centroids: tensor of shape (k, n_features)
    max_iterations: maximum number of iterations
    Returns a list of k centroids as tuples, rounded to 4 decimals.
    """
    # Convert to tensors
    points_t = torch.as_tensor(points, dtype=torch.float)
    centroids = torch.as_tensor(initial_centroids, dtype=torch.float)

    #step 1 
    for _ in range(max_iterations):
        distances=torch.cdist(points_t,centroids)

        #assign to mnearest centroid 

        labels=torch.argmin(distances,dim=1)
        centrid_new=centroids.clone()
        for i in range(k):
            cluster_points=points_t[labels==i]

            if len(cluster_points)>0:
                centrid_new[i]=torch.mean(cluster_points,dim=0)
        if torch.allclose(centrid_new,centroids):
            break
        
        centroids=centrid_new

    # Your implementation here
    result=[]

    for centroid in centroids :
        result.append(tuple(round(x.item(),4) for x in centroid))
    return result 
