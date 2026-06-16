import pandas as pd
import numpy as np
import math

class Node():
    def __init__(self, feature=None, children=None, value=None, branch_value=None):#TODO="Other information about that node you wana show and need."):
        # TODO: Initialize node attributes
        self.feature = feature
        self.children = children
        self.value = value
        self.branch_value = branch_value

    def add_children(self, branch_value, child):

        child.branch_value = branch_value
        if self.children is None:
            self.children = []
        self.children.append(child)

    def __repr__(self):
        
        child_list = []
        if self.children:
            for c in self.children:
                child_list.append(c.branch_value)

        if self.feature is None:
            return f"Leaf(value = {self.value})"
        return f"Node(feature = {self.feature}, {child_list})"
    
class DecisionTree():
    def __init__(self, mode="gain or gini?", max_Depth=float("inf"), min_Samples=2,
                 pruning_threshold="What is diffrent when change mode?", root = None):#TODO="Any desired hyperparameters"):
       
       self.mode = mode
       self.max_Depth = max_Depth
       self.min_Samples = min_Samples
       self.pruning_threshold = pruning_threshold
       self.root = root
       # You can change all class properties for better performance!
       # TODO: Initialize tree hyperparameters and root node
       #pass

    def _create_Tree(self, X, Y, depth=0):
        num_Samples = len(Y)
        
        if (num_Samples < self.min_Samples or depth >= self.max_Depth or len(set(Y)) == 1):
            return Node(value=self._calculate_Value(Y))
        
        best_Feature = self._get_best_Feature(X, Y)
        
        children = []
        
        for (branch_value, Xi, Yi) in best_Feature.feature_values:
            
            if len(Yi) == 0:
                continue
            
            if len(Yi) == num_Samples:
                 continue
                 
            child = self._create_Tree(Xi, Yi, depth+1)
            children.append((branch_value,child))

        if not children:
            return Node(value=self._calculate_Value(Y))

        best_feature_node = Node(feature=best_Feature.feature)

        try:
            best_feature_node.value = Y.value_counts().idxmax()
        except:
            best_feature_node.value = Y[0]

        for (i, j) in children:
            best_feature_node.add_children(i, j)

        return best_feature_node
            
            
        # TODO: Create leaf node with predicted value

    def _get_best_Feature(self, X, Y):

        result_gain = {}
        result_gini = {}

        if self.mode == "gain":
           
            for feature in X.columns:
                result_gain[feature] = self._information_Gain(X[feature], X, Y)

            #max_gain = list(result_gain.values())[0]
            #for i in result_gain:
            #    if result_gain[i] > max_gain:
            #        max_gain = result_gain[i]

            #for key, value in result_gain.items():
            #    if value == max_gain:
            #        best_feature = key

            best_feature = max(result_gain, key=result_gain.get)

            feature_values_list = []
            for value in X[best_feature].unique():
                X_subset = X[X[best_feature] == value]
                Y_subset = Y[X[best_feature] == value]
                branch_value = value
                feature_values_list.append((branch_value, X_subset, Y_subset))

            node = Node(feature=best_feature, children={})
            node.feature_values = feature_values_list
            return node

            #return {
            #        "feature": best_feature,
            #        "feature_values": feature_values_list
            #    }

            #return Node(feature=best_feature)

            
           # TODO: Calculate information gain for each feature
           #pass

        elif self.mode == "gini":
           
            for feature in X.columns:
                result_gini[feature] = self._gini_Split(X[feature], X, Y)

            #min_gini = list(result_gini.values())[0]
            #for i in result_gini:
            #    if result_gini[i] < min_gini:
            #        min_gini = result_gini[i]

            #for key, value in result_gini.items():
            #    if value == min_gini:
            #        best_feature = key

            best_feature = min(result_gini, key=result_gini.get)

            feature_values_list = []
            for value in X[best_feature].unique():
                X_subset = X[X[best_feature] == value]
                Y_subset = Y[X[best_feature] == value]
                branch_value = value
                feature_values_list.append((branch_value, X_subset, Y_subset))

            #return {
            #        "feature": best_feature,
            #        "feature_values": feature_values_list
            #    }

            node = Node(feature=best_feature, children={})
            node.feature_values = feature_values_list
            return node
            #return Node(feature=best_feature)
        
           # TODO: Calculate gini split for each feature
           #pass
        
        # TODO: Select and return best feature as Node
        #pass
        
    def _information_Gain(self, feature, X, Y):
        
        def entropy(y):

            if len(y) == 0:
                return 0
            
            _, counts = np.unique(y, return_counts=True)
            probabilities = counts / len(y)
            probabilities = probabilities[probabilities > 0]
            entropy_val = -np.sum(probabilities * np.log2(probabilities))
            
            return entropy_val
        
        parent_entropy = entropy(Y)
        remainders = []
        
        feature_values = feature.values 
        
        for value in feature.unique():

            y_k = Y[feature_values == value]
            w = len(y_k) / len(Y)
            r = w * entropy(y_k)
            remainders.append(r)

        remainder = np.sum(remainders)
        gain = parent_entropy - remainder
                
        return gain


            # TODO: Calculate weighted entropy for each value
            
            # TODO: Calculate information gain
            #pass
        
        # TODO: Return information gain
        #pass
    
    def _gini_Split(self, feature, X, Y):
        
        def gini(y):

            if len(y) == 0:
                return 0
            
            _, counts = np.unique(y, return_counts=True)
            probabilities = counts / len(y)
            gini_val = 1 - np.sum(probabilities**2)
            
            return gini_val
        
        ginis = []
        
        feature_values = feature.values

        for value in feature.unique():
            
            y_k_2 = Y[feature_values == value]
            w = len(y_k_2) / len(Y)
            gi = w * gini(y_k_2)
            ginis.append(gi)

        final_gini = np.sum(ginis)

        return final_gini

        # TODO: Calculate gini split
            #pass

        # TODO: Return gini split value
        #pass

    def _calculate_Value(self, Y):
        # Where is it used and what does it do?
        return max(set(Y), key=list(Y).count)

    def fit(self, X_Train, Y_Train):
        self.root = self._create_Tree(X_Train, Y_Train)

    #def predict(self, X):
    #    def _move_Tree(sample, root):

    #        if root is None:
    #            #return False
    #            return None
            
    #        if root.value is not None and (not root.children or len(root.children) == 0):
    #            return root.value

    #        #if not root.children:
    #        #    return root.value
            
    #        if root.feature in sample:
    #            feature_value = sample[root.feature]
    #        else:
    #            feature_value = None
            
    #        #child_node = root.children.get(feature_value)
    #        child_node = None
    #        for child in root.children:
    #            if child.branch_value == feature_value:
    #                child_node = child
    #                break

    #        if child_node is None:
    #            return root.value

    #        return _move_Tree(sample, child_node)

            # TODO: If leaf node return pred value, Or find recursively leaf node
            #pass
        
    #    predictions = []

    #    for i, j in X.iterrows():
    #        sample = j.to_dict()
    #        predictions.append(_move_Tree(sample, self.root))

    #    return predictions

        # TODO: Apply _move_Tree to each sample in X
        #pass

    def predict(self, X, start_node=None):

        def _move_Tree(sample, node):
            
            if node is None:
                return None
            
            if node.value is not None and (not node.children or len(node.children) == 0):
                return node.value

            feature_to_split = node.feature
            
            if feature_to_split is None:
                 return node.value 

            if feature_to_split in sample:
                feature_value = sample[feature_to_split]
            else:
                return node.value

            child_node = None
            if node.children:
                for child in node.children:
                    if child.branch_value == feature_value:
                        child_node = child
                        break

            if child_node is None:
                return node.value 

            return _move_Tree(sample, child_node)
        
        if start_node is None:
            start_node = self.root
            
        predictions = []
        for i, j in X.iterrows():
            sample = j.to_dict()
            predictions.append(_move_Tree(sample, start_node))
        
        return pd.Series(predictions, index=X.index)
    
    def post_prune(self, X_val, Y_val):
    
        print("Starting Post-Pruning (Reduced Error Pruning)...")

        if not isinstance(Y_val, pd.Series):
             Y_val = pd.Series(Y_val, index=X_val.index)
             
        self._prune_recursive(self.root, X_val, Y_val)
        print("Pruning finished.")

    def _prune_recursive(self, node, X_val, Y_val):
        
        if node.value is not None and (not node.children or len(node.children) == 0):
            return

        if node.children:
            feature_to_split_on = node.feature
            if feature_to_split_on is None:
                 return

            for child in node.children:

                branch_val = child.branch_value
                
                val_indices = X_val[feature_to_split_on] == branch_val
                X_val_child = X_val[val_indices]
                Y_val_child = Y_val.loc[val_indices] 

                if not X_val_child.empty:
                    self._prune_recursive(child, X_val_child, Y_val_child)

        if Y_val.empty:
            return

        predictions_unpruned = self.predict(X_val, start_node=node)
        acc_unpruned = (Y_val == predictions_unpruned).mean()

        try:
            majority_class = self._calculate_Value(Y_val) 
        except Exception as e: 
            if not Y_val.empty:
                majority_class = Y_val.iloc[0]
            else:
                return

        acc_pruned = (Y_val == majority_class).mean()

        if node.children:
            if acc_pruned >= acc_unpruned:
                print(f"  >>> PRUNING NODE: {node.feature}! (Acc {acc_unpruned:.4f} -> {acc_pruned:.4f})")
                node.feature = None
                node.children = None
                node.value = majority_class