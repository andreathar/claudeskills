---
name: unity-code-standards
description: Enforce C# coding standards and Unity-specific patterns. Use this skill when reviewing C# scripts for Unity best practices, checking for common anti-patterns, validating MonoBehaviour lifecycle usage, analyzing memory allocation and GC pressure, reviewing coroutine patterns, or recommending ScriptableObject usage.
---

# Unity Code Standards

Review and enforce C# coding standards specific to Unity development, identifying anti-patterns and performance issues.

## Overview

This skill helps enforce:
- Unity-specific C# coding conventions
- MonoBehaviour lifecycle best practices
- Performance-oriented coding patterns
- Memory management and GC optimization
- Coroutine usage patterns
- ScriptableObject architecture

## When to Use This Skill

Use when:
- Reviewing pull requests with Unity code
- Auditing codebase for anti-patterns
- Onboarding new team members
- Establishing coding standards
- Optimizing performance-critical code

## Code Review Checklist

### MonoBehaviour Lifecycle

**Check for:**
- Proper use of Awake vs Start
- Update vs FixedUpdate vs LateUpdate usage
- OnEnable/OnDisable for event subscription
- Avoiding empty lifecycle methods
- Correct initialization order

**Reference:** Load [Lifecycle Guide](./references/lifecycle-guide.md)

### Performance Patterns

**Common anti-patterns:**
- FindObjectOfType in Update
- Camera.main in loops
- GetComponent every frame
- String concatenation in loops
- New allocations in Update
- SendMessage usage

**Reference:** Load [Performance Patterns](./references/performance-patterns.md)

### C# Coding Standards

**Enforce:**
- Consistent naming conventions (PascalCase for classes, camelCase for private fields)
- [SerializeField] for inspector-exposed private fields
- Proper encapsulation (properties over public fields)
- XML documentation comments
- Meaningful variable names
- Single Responsibility Principle

**Reference:** Load [C# Standards](./references/unity-csharp-standards.md)

### Code Templates

**Use templates from:** `assets/templates/`
- MonoBehaviour template
- Singleton pattern
- Object pool pattern
- State machine pattern
- ScriptableObject patterns

## Review Process

1. **Scan for anti-patterns** - Check common performance issues
2. **Validate lifecycle usage** - Ensure correct MonoBehaviour usage
3. **Check naming conventions** - Enforce consistent style
4. **Review memory allocation** - Identify GC pressure sources
5. **Suggest improvements** - Provide specific, actionable feedback

## Example Review

```csharp
// ❌ Anti-pattern
void Update()
{
    Player player = FindObjectOfType<Player>(); // Expensive!
    Camera cam = Camera.main; // Calls FindGameObjectsWithTag!
    string message = "Health: " + health; // Allocation!
}

// ✅ Corrected
private Player player;
private Camera mainCamera;

void Start()
{
    player = FindObjectOfType<Player>(); // Cache once
    mainCamera = Camera.main;
}

void Update()
{
    // Use cached references
}
```
