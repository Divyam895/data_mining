import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris, load_breast_cancer
from sklearn.model_selection import train_test_split,cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report,silhouette_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.cluster import KMeans

# Load datasets
iris = load_iris()
cancer = load_breast_cancer()

# Convert into DataFrames
df_iris = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

df_iris['target'] = iris.target

df_cancer = pd.DataFrame(
    cancer.data,
    columns=cancer.feature_names
)

df_cancer['target'] = cancer.target

print("Iris Dataset")
print(df_iris.head())
print(df_iris.shape)
print(df_iris.info())
print(df_iris['target'].value_counts())

print("\nCancer Dataset")
print(df_cancer.head())
print(df_cancer.shape)
print(df_cancer.info())
print(df_cancer['target'].value_counts())

print(df_iris.isnull().sum())
print("Duplicates:", df_iris.duplicated().sum())

print(df_cancer.isnull().sum())
print("Duplicates:", df_cancer.duplicated().sum())

df_iris=df_iris.drop_duplicates()

X_iris = df_iris.drop('target', axis=1)
y_iris = df_iris['target']

X_cancer = df_cancer.drop('target', axis=1)
y_cancer = df_cancer['target']

X_train, X_test, y_train, y_test = train_test_split(
    X_iris, y_iris,
    test_size=0.25,
    random_state=42,
    stratify=y_iris
)

print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)

scaler= StandardScaler()

# Fit on training data and transform it
X_train_scaled = scaler.fit_transform(X_train)

# Transform testing data using training statistics
X_test_scaled = scaler.transform(X_test)

print("Before scaling:")
print(X_train.head())

print("\nAfter scaling:")
print(X_train_scaled[:5])

print("Means:", X_train_scaled.mean(axis=0))
print("Standard deviations:", X_train_scaled.std(axis=0))

# training model naiveBayes
model = GaussianNB()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)

# accuracy score
accuracy=accuracy_score(y_test,y_pred)
print("Accuracy:",accuracy)

# confusion matrix
cm = confusion_matrix(y_test,y_pred)
print(cm)

# precision,recall
print(classification_report(y_test,y_pred))

# training model KNN
knn=KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_scaled,y_train)
knn_y_pred=knn.predict(X_test_scaled)

# accuracy score
accuracy=accuracy_score(y_test,knn_y_pred)
print("Accuracy:",accuracy)

# confusion matrix
cm = confusion_matrix(y_test,knn_y_pred)
print(cm)

# precision,recall
print(classification_report(y_test,knn_y_pred))

# different k values
k_values = [1, 3, 5, 7, 9,11]

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)

    predictions = knn.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, predictions)

    print(f"K = {k}, Accuracy = {accuracy:.4f}")

# training model DT
dt=DecisionTreeClassifier(random_state=42)
dt.fit(X_train,y_train)
dt_y_pred=dt.predict(X_test)

# accuracy score
accuracy=accuracy_score(y_test,dt_y_pred)
print("DT_Accuracy:",accuracy)

# confusion matrix
cm=confusion_matrix(y_test,dt_y_pred)
print(cm)

# classification report
print(classification_report(y_test,dt_y_pred))

# different depths
depths = [1, 2, 3, 4, 5, None]

for depth in depths:
    dt = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    dt.fit(X_train, y_train)
    predictions = dt.predict(X_test)

    print(
        f"Depth = {depth}, "
        f"Accuracy = {accuracy_score(y_test, predictions):.4f}"
    )

for depth in depths:
    dt = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    dt.fit(X_train, y_train)

    train_acc = accuracy_score(
        y_train, dt.predict(X_train)
    )

    test_acc = accuracy_score(
        y_test, dt.predict(X_test)
    )

    print(
        f"Depth={depth}, "
        f"Train={train_acc:.4f}, "
        f"Test={test_acc:.4f}"
    )


# random subsampling validation
accuracies = []

for i in range(10):
    X_train, X_test, y_train, y_test = train_test_split(
        X_iris, y_iris,
        test_size=0.25,
        random_state=i,
        stratify=y_iris
    )

    model = GaussianNB()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracies.append(accuracy_score(y_test, predictions))

print("Individual accuracies:", accuracies)
print("Average accuracy:", np.mean(accuracies))
print("Standard deviation:", np.std(accuracies))

# k-fold cross validation   
model = GaussianNB()

scores = cross_val_score(
    model,
    X_iris,
    y_iris,
    cv=5,
    scoring='accuracy'
)

print("Fold accuracies:", scores)
print("Average accuracy:", scores.mean())

# k-means clustering
X_scaled=scaler.fit_transform(X_iris)
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X_scaled)

labels = kmeans.labels_
centroids = kmeans.cluster_centers_ 
print("labels:",labels)
print("centroids:",centroids)

for k in [2, 3, 4, 5]:
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X_scaled)

    print("K:", k)
    print("WCSS:", km.inertia_)
    print("Centroids:\n", km.cluster_centers_)
    print()

# elbow method (plotting k against WCSS)
k_values = [2, 3, 4, 5]
wcss = []

for k in k_values:
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X_scaled)
    wcss.append(km.inertia_)

plt.plot(k_values, wcss, marker='o')
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS")
plt.title("Elbow Method")
plt.show()

#silhouette score
for k in [2, 3, 4, 5]:
    km = KMeans(n_clusters=k, random_state=42)
    labels = km.fit_predict(X_scaled)

    score = silhouette_score(X_scaled, labels)
    print(f"K={k}, Silhouette Score={score:.4f}")

#visualising clusters
km = KMeans(n_clusters=3, random_state=42)
labels = km.fit_predict(X_scaled)

plt.scatter(X_scaled[:, 2], X_scaled[:, 3], c=labels)
plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("K-means Clustering (K=3)")
plt.show()

centroids = km.cluster_centers_

plt.scatter(X_scaled[:, 2], X_scaled[:, 3], c=labels)
plt.scatter(centroids[:, 2], centroids[:, 3],
            marker='X', s=200, c='red', label='Centroids')

plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("K-means Clustering with Centroids")
plt.legend()
plt.show()
