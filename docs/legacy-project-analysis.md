# Legacy Project Analysis

This document explains the starting point for the rebuild.

## What The Original Repo Did

The original repository was a small prototype proving that Recraft could be called from Python while optionally pulling prompt inputs and reference images from Google Sheets.

It showed three broad experiments:

- direct API calls to image generation
- fetching image URLs from Google Sheets
- downloading a reference image and using it as part of a generation flow

What it did not cover were other important official API capabilities such as custom style creation and image-to-image editing. Those are now included in the rebuilt guide.

## What Needed Improvement

### 1. Secret management

The original repo contained a hardcoded Recraft API token in source code. That makes the project unsafe to publish as a public reference.

### 2. Machine-specific paths

Google Sheets credentials were loaded from a hardcoded Windows path. That made the code non-portable and hard for other developers to run.

### 3. Repository structure

There was no README, no dependency manifest, no architecture explanation, and no separation between reusable code and one-off experiments.

### 4. Committed output artifacts

Generated files such as image outputs and CSV exports were committed into the root of the repository, which makes a public learning repo feel cluttered and misleading.

### 5. Auto-running scripts

The main script executed work at import time, which is dangerous for libraries, examples, and public starter repos.

## What This Rebuild Changed

- removed hardcoded secrets from the published codebase
- replaced machine-specific assumptions with environment-based configuration
- created a reusable client module
- added curl and Python examples
- documented models, endpoints, pricing, and production concerns
- added diagrams and source verification notes

## Architectural Lesson

The original prototype mixed three responsibilities in one place:

- collecting inputs
- calling the API
- saving outputs

A more maintainable public architecture separates those concerns so developers can reuse each part independently.
