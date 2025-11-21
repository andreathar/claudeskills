---
name: unity-ecs-dots
description: Guide developers in Unity's Data-Oriented Technology Stack (DOTS) and Entity Component System (ECS). Use this skill when converting GameObject-based code to ECS, designing system architecture, optimizing with the Job System, implementing Burst compiler optimizations, applying ECS design patterns, or profiling DOTS performance.
---

# Unity ECS & DOTS

Guide implementation of Unity's Data-Oriented Technology Stack (DOTS) and Entity Component System (ECS).

## Overview

Covers:
- ECS fundamentals and architecture
- Converting GameObject code to ECS
- System design patterns
- Job System optimization
- Burst compiler usage
- DOTS performance profiling

## When to Use

Use when:
- Migrating to DOTS architecture
- Designing high-performance systems
- Implementing massive entity counts
- Optimizing CPU-bound gameplay
- Learning ECS patterns

## ECS Core Concepts

### Components (Data)
Pure data structs implementing IComponentData:
```csharp
public struct Health : IComponentData
{
    public float Value;
    public float Max;
}
```

### Systems (Logic)
Process entities with specific component combinations:
```csharp
public partial struct HealthRegenSystem : ISystem
{
    public void OnUpdate(ref SystemState state)
    {
        foreach (var health in
            SystemAPI.Query<RefRW<Health>>())
        {
            health.ValueRW.Value =
                math.min(health.ValueRO.Value + 1f * SystemAPI.Time.DeltaTime,
                         health.ValueRO.Max);
        }
    }
}
```

### Entities (Container)
ID that groups components together.

**Reference:** Load [ECS Fundamentals](./references/ecs-fundamentals.md)

## Job System

Parallel execution for performance:
```csharp
[BurstCompile]
public partial struct MovementJob : IJobEntity
{
    public float DeltaTime;

    void Execute(ref Position position, in Velocity velocity)
    {
        position.Value += velocity.Value * DeltaTime;
    }
}
```

**Reference:** Load [Job System Guide](./references/job-system-guide.md)

## Burst Compiler

AOT compilation for maximum performance:
- Add [BurstCompile] attribute
- Use Unity.Mathematics (math library)
- Avoid managed references
- Use NativeArray for collections

**Reference:** Load [Burst Optimization](./references/burst-optimization.md)

## Conversion Strategies

### GameObject → ECS Migration

1. Identify data components
2. Create IComponentData structs
3. Design systems for logic
4. Convert MonoBehaviours to authoring components
5. Test incrementally

**Templates:** Use `assets/ecs-templates/` for common patterns

## Performance Benefits

- Cache-friendly data layout
- Burst-compiled code (10-100x faster)
- Parallel Job System execution
- Massive entity counts (millions)
- Predictable performance

## References

Load as needed:
- [ECS Fundamentals](./references/ecs-fundamentals.md)
- [Job System Guide](./references/job-system-guide.md)
- [Burst Optimization](./references/burst-optimization.md)
