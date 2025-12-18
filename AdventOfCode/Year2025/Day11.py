# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"
from collections import deque


def getInput():
    inpt = {}

    with open(inFile, 'r') as f:
        for line in f:
            if line[-1] == '\n':
                line = line[:-1]
            line = line.split(' ')
            node = line[0][:-1]
            edges = [x for x in line[1:]]
            inpt[node] = edges
    
    return inpt
            

def recursivePathsToOut(currNode:str, nodeEdges:dict, nodePathsToOut:dict)->int:
    """
    Finds the number of valid paths from the input node to the node labeled "out".

    :param str currNode: String for the node ID to get the number of paths for.
    :param dict nodeEdges: Dict storing one-way edges between nodes.
    :param dict nodePathsToOut: Dict storing each node's number of paths to the "out" node to reduce recursion calls.
    :returns int: The number of paths that are between currNode and "out" node.
    """
    #Recursion break if this node is "out"
    if currNode == "out":
        return 1
    
    numPaths = 0
    for adj in nodeEdges[currNode]:
        #If already seen, we used the previously-found value for this node
        if adj in nodePathsToOut.keys():
            numPaths += nodePathsToOut[adj]
        #If the node's value hasn't been found yet, recursive call to get its value
        else:
            numPaths += recursivePathsToOut(adj, nodeEdges, nodePathsToOut)
    #Storing this node's number of paths in our dict for future reference
    nodePathsToOut[currNode] = numPaths
    return numPaths


def solution1():
    nodeEdges = getInput() #key: str for node name, value: list of strings for connected nodes
    nodePathsToOut = {} #key: str for node name, value: int for the number of paths leading to the 'out' node

    return recursivePathsToOut('you', nodeEdges, nodePathsToOut)


def recursivePathsToTarget(currNode:str, targetNode:str, nodeEdges:dict, nodePathsToTarget:dict)->int:
    """
    Finds the number of valid paths from the input node to the target node.

    :param str currNode: String for the node ID to get the number of paths for.
    :param str targetNode: String for the node ID to find the paths to.
    :param dict nodeEdges: Dict storing one-way edges between nodes.
    :param dict nodePathsToTarget: Dict storing each node's number of paths to the "out" node to reduce recursion calls.
    :returns int: The number of paths that are between currNode and the targetNode.
    """
    #Recursion break if this node is the target
    if currNode == targetNode:
        return 1
    
    numPaths = 0
    for adj in nodeEdges[currNode]:
        #If already seen, we used the previously-found value for this node
        if adj in nodePathsToTarget.keys():
            numPaths += nodePathsToTarget[adj]
        #If the node's value hasn't been found yet, recursive call to get its value
        else:
            numPaths += recursivePathsToTarget(adj, targetNode, nodeEdges, nodePathsToTarget)
    #Storing this node's number of paths in our dict for future reference
    nodePathsToTarget[currNode] = numPaths
    return numPaths


def solution2():
    nodeEdges = getInput() #key: str for node name, value: list of strings for connected nodes
    nodeEdges['out'] = [] #The out node needs to appear in the nodeEdges keys since it will be checked in recursion

    """
    Getting paths for the following:
        svr to fft
        svr to dac
        fft to dac
        dac to fft
        fft to out
        dac to out
    nodePathsToTarget has to be reset each time or else the values will be saved between DFS
    """
    nodePathsToTarget = {}
    svr_to_fft = recursivePathsToTarget('svr', 'fft', nodeEdges, nodePathsToTarget)
    nodePathsToTarget = {}
    svr_to_dac = recursivePathsToTarget('svr', 'dac', nodeEdges, nodePathsToTarget)
    nodePathsToTarget = {}
    fft_to_dac = recursivePathsToTarget('fft', 'dac', nodeEdges, nodePathsToTarget)
    nodePathsToTarget = {}
    dac_to_fft = recursivePathsToTarget('dac', 'fft', nodeEdges, nodePathsToTarget)
    nodePathsToTarget = {}
    dac_to_out = recursivePathsToTarget('dac', 'out', nodeEdges, nodePathsToTarget)
    nodePathsToTarget = {}
    fft_to_out = recursivePathsToTarget('fft', 'out', nodeEdges, nodePathsToTarget)

    ans = 0
    #If there is no path from fft to dac, then we must go from svr->dac->fft->out
    if fft_to_dac == 0:
        ans = svr_to_dac * dac_to_fft * fft_to_out
    #If there is no path from dac to fft, then we must go from svr->fft->dac->out
    else:
        ans = svr_to_fft * fft_to_dac * dac_to_out

    return ans


#print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())