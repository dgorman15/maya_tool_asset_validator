"""
Maya Scene Validator Tool

A lightweight production-style tool for scanning Maya scenes and identifying common asset issues such as naming, transforms, and history.

Built for technical art / pipeline workflow practice.
"""


import maya.cmds as cmds

WINDOW_NAME = "sceneValidatorUI"

issue_map = {}


# ---------------- MESHES ----------------
def get_mesh_objects():

    shapes = cmds.ls(type="mesh", long=True) or []

    meshes = []
    seen = set()

    for shape in shapes:

        parent = cmds.listRelatives(
            shape,
            parent=True,
            fullPath=True
        ) or []

        if not parent:
            continue

        obj = parent[0]

        if obj in seen:
            continue

        seen.add(obj)

        meshes.append((obj, shape))

    return meshes


# ---------------- HISTORY ----------------
def has_history(shape):

    hist = cmds.listHistory(shape) or []

    return any(cmds.nodeType(n).startswith("poly") for n in hist)


# ---------------- SCAN ----------------
def scan_scene(*args):
    
    global issue_map
    issue_map = {}

    cmds.textScrollList("issueList", e=True, removeAll=True)
        
    issue_count = 0

    meshes = get_mesh_objects()
    
    print("\n----- SCAN -----")

    for obj, shape in meshes:
        print(obj, "->", shape)

    for obj, shape in meshes:

        short = obj.split("|")[-1]

        # store issues PER OBJECT (not per message)
        object_issues = []

        # NAME
        if short.startswith(("pCube", "pSphere", "pCylinder")):
            object_issues.append(("NAME", obj, f"[NAME] Default name: {short}"))

        # TRANSFORM
        pos = cmds.xform(obj, q=True, ws=True, t=True)
        rot = cmds.xform(obj, q=True, ws=True, ro=True)
        scale = cmds.xform(obj, q=True, ws=True, s=True)

        if pos != [0,0,0] or rot != [0,0,0] or scale != [1,1,1]:
            object_issues.append(("TRANSFORM", obj, f"[TRANSFORM] Non-default transform: {short}"))

        # HISTORY
        if has_history(shape):
            object_issues.append(("HISTORY", obj, f"[HISTORY] Exists: {short}"))

        # append results safely
        for issue_type, obj, msg in object_issues:
            cmds.textScrollList("issueList", e=True, append=msg)

            # 🔥 KEY FIX: store per OBJECT + TYPE, not message
            issue_map[msg] = (obj, issue_type)
            
            issue_count += 1
            
    if issue_count == 0:
        cmds.textScrollList(
            "issueList",
            e=True,
            append="✓ Scene is clean"
        )


# ---------------- FIX ----------------
def fix_selected_issue(*args):

    sel = cmds.textScrollList("issueList", q=True, selectItem=True)

    if not sel:
        return

    obj, issue_type = issue_map.get(sel[0], (None, None))

    if not obj:
        return

    # FIX only what is needed (no forced coupling)
    if issue_type == "TRANSFORM":
        cmds.makeIdentity(obj, apply=True, translate=True, rotate=True, scale=True)

    elif issue_type == "HISTORY":
        cmds.delete(obj, constructionHistory=True)

    elif issue_type == "NAME":
        short = obj.split("|")[-1]
        cmds.rename(obj, "asset_" + short)

    scan_scene()
    
        
def on_issue_selected():

    sel = cmds.textScrollList(
        "issueList",
        q=True,
        selectItem=True
    )

    if not sel:
        return

    obj, issue_type = issue_map.get(
        sel[0],
        (None, None)
    )
    
    if not obj:
        return

    if obj and cmds.objExists(obj):
        cmds.select(obj, replace=True)


# ---------------- UI ----------------
def create_ui():

    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)

    cmds.window(WINDOW_NAME, title="Scene Validator Tool", widthHeight=(400, 300))
    cmds.columnLayout(adjustableColumn=True)

    cmds.button(label="Scan Scene", command=scan_scene)
    cmds.button(label="Fix Selected Issue", command=fix_selected_issue)

    cmds.textScrollList(
    "issueList",
    numberOfRows=8,
    selectCommand=on_issue_selected
)

    cmds.showWindow()


create_ui()