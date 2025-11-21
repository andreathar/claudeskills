---
name: unity-testing-framework
description: Create and manage Unity tests using the Unity Test Framework. Use this skill when generating test templates, reviewing test coverage, creating PlayMode test scenarios, creating EditMode test scenarios, mocking MonoBehaviour dependencies, or setting up performance testing utilities.
---

# Unity Testing Framework

Create comprehensive tests for Unity projects using Unity Test Framework (UTF).

## Overview

Provides:
- Test template generation
- PlayMode and EditMode test patterns
- MonoBehaviour testing strategies
- Mock object creation
- Test organization best practices

## When to Use

Use when:
- Writing unit tests for Unity code
- Setting up test infrastructure
- Mocking Unity dependencies
- Testing game mechanics
- Implementing TDD workflow

## Test Types

### EditMode Tests
- Run in Unity Editor (fast)
- Test logic without Unity runtime
- No MonoBehaviour dependencies
- Synchronous execution

### PlayMode Tests
- Run in Play Mode (slower)
- Test MonoBehaviour components
- Test Unity runtime features
- Asynchronous execution support

**Reference:** Load [Unity Test Framework](./references/unity-test-framework.md)

## Test Templates

Use templates from `assets/test-templates/`:
- EditMode test template
- PlayMode test template
- MonoBehaviour test template
- Integration test template

## Testing Patterns

### Testing MonoBehaviours

```csharp
[Test]
public void PlayerTakesDamage_ReducesHealth()
{
    // Arrange
    var gameObject = new GameObject();
    var player = gameObject.AddComponent<Player>();
    player.health = 100;

    // Act
    player.TakeDamage(30);

    // Assert
    Assert.AreEqual(70, player.health);

    // Cleanup
    Object.DestroyImmediate(gameObject);
}
```

### Async Testing

```csharp
[UnityTest]
public IEnumerator PlayerJumps_ReachesMaxHeight()
{
    var player = CreateTestPlayer();

    player.Jump();

    yield return new WaitForSeconds(0.5f);

    Assert.Greater(player.transform.position.y, 2.0f);
}
```

**Reference:** Load [Test Patterns](./references/test-patterns.md)

## Script: Test Generation

Use `scripts/generate_tests.py` to auto-generate test stubs for classes.
