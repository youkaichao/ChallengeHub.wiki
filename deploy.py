import os
def processDir(someDir):
    """
    ``someDir`` shold be absolute path
    this function returns a list of lines
    """
    dirs = [x for x in os.listdir(someDir) if os.path.isdir(os.path.join(someDir, x)) and not x.startswith('.')]
    files = [x for x in os.listdir(someDir) if not os.path.isdir(os.path.join(someDir, x)) and x.endswith('.md') and not x.startswith('_')]
    ans = []
    for file in files:
        ans.append('- [%s](%s)'%(file[:-3], file[:-3]))
    for eachDir in dirs:
        ans.append('- ' + eachDir)
        eachDir = os.path.join(someDir, eachDir)
        eachAns = processDir(eachDir)
        for eachline in eachAns:
            ans.append('  ' + eachline)
    return ans
ans = processDir(os.path.abspath('.'))
with open('_Sidebar.md','w',encoding='utf-8') as f:
    for line in ans:
        f.write(line + '\n')
print(ans)
