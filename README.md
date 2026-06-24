# Maya Scene Validator Tool

A lightweight Maya Python tool designed to scan scenes for common asset issues and support production-style validation workflows.

## Demo

![Maya Scene Validator Tool](maya_scene_validator_demo.gif)

## Overview
This tool was developed as part of my transition into Technical Art and automation-focused development. It demonstrates Python scripting within Maya and reflects production pipeline thinking used in VFX and animation environments.

## Features
- Scene scanning for mesh objects
- Detects common issues:
  - Default naming conventions
  - Non-default transforms
  - Construction history presence
- Interactive UI for selecting and fixing issues
- Automated fix actions for common problems

## Tech Used
- Python
- Maya `cmds`
- UI tools (cmds textScrollList, buttons, callbacks)

## Purpose
Built to simulate real-world asset validation tools used in production pipelines, with a focus on improving workflow efficiency and identifying asset issues early in a scene.

## Notes
This is an early-stage technical art tool built for learning and workflow automation practice.