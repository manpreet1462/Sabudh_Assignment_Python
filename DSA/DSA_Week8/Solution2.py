# Q2: Simplify Unix-style path

def simplifyPath(path: str) -> str:
    stack = []
    for part in path.split("/"):
        if part == "" or part == ".":
            continue
        elif part == "..":
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return "/" + "/".join(stack)


print(simplifyPath("/home/"))           
print(simplifyPath("/home//foo/"))         
print(simplifyPath("/home/user/Documents/../Pictures")) 
print(simplifyPath("/../"))               
print(simplifyPath("/.../a/../b/c/../d/./")) 
