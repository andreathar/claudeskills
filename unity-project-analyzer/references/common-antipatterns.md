# Unity Common Anti-Patterns

## Overview

This document catalogs common anti-patterns in Unity development that lead to poor performance, maintenance issues, or bugs. Each pattern includes detection methods, impact analysis, and recommended solutions.

## Performance Anti-Patterns

### 1. FindObjectOfType/FindObjectsOfType in Update/FixedUpdate

**Anti-Pattern:**
```csharp
void Update()
{
    Player player = FindObjectOfType<Player>();
    player.TakeDamage(1);
}
```

**Why It's Bad:**
- Scans entire scene hierarchy every frame
- O(n) complexity where n = GameObjects in scene
- Causes significant CPU overhead at scale

**Detection:**
- Search for `FindObjectOfType` or `FindObjectsOfType` in Update/FixedUpdate/LateUpdate methods

**Impact:** Critical for performance

**Solution:**
```csharp
private Player player;

void Start()
{
    player = FindObjectOfType<Player>(); // Cache once
}

void Update()
{
    player.TakeDamage(1);
}
```

**Better Solutions:**
- Singleton pattern for unique objects
- Dependency injection
- Event systems
- Manager classes with cached references

---

### 2. Camera.main in Update Loop

**Anti-Pattern:**
```csharp
void Update()
{
    Camera cam = Camera.main; // Calls FindGameObjectsWithTag internally!
    transform.LookAt(cam.transform.position);
}
```

**Why It's Bad:**
- `Camera.main` internally uses `FindGameObjectsWithTag("MainCamera")`
- Expensive tag-based search every frame
- Unnecessary overhead

**Detection:**
- Search for `Camera.main` in Update/FixedUpdate/LateUpdate

**Impact:** Medium to High

**Solution:**
```csharp
private Camera mainCamera;

void Start()
{
    mainCamera = Camera.main; // Cache once
}

void Update()
{
    transform.LookAt(mainCamera.transform.position);
}
```

---

### 3. GetComponent Every Frame

**Anti-Pattern:**
```csharp
void Update()
{
    Rigidbody rb = GetComponent<Rigidbody>();
    rb.AddForce(Vector3.up);
}
```

**Why It's Bad:**
- GetComponent has overhead (internal component lookup)
- Completely unnecessary when component doesn't change
- Multiplied by number of objects and framerate

**Detection:**
- Search for `GetComponent` in Update/FixedUpdate/LateUpdate
- Look for repeated GetComponent calls in general

**Impact:** Medium

**Solution:**
```csharp
private Rigidbody rb;

void Awake()
{
    rb = GetComponent<Rigidbody>();
}

void Update()
{
    rb.AddForce(Vector3.up);
}
```

---

### 4. String Concatenation in Loops

**Anti-Pattern:**
```csharp
string result = "";
for (int i = 0; i < 1000; i++)
{
    result += i.ToString(); // Creates new string each iteration!
}
```

**Why It's Bad:**
- Strings are immutable in C#
- Each concatenation creates a new string object
- Generates massive garbage (GC pressure)
- O(n²) complexity for string building

**Detection:**
- Search for `+=` with string variables in loops
- Look for string concatenation in frequently called methods

**Impact:** High (causes GC spikes)

**Solution:**
```csharp
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 1000; i++)
{
    sb.Append(i);
}
string result = sb.ToString();
```

---

### 5. Instantiate/Destroy in Tight Loops

**Anti-Pattern:**
```csharp
void Update()
{
    for (int i = 0; i < 10; i++)
    {
        GameObject bullet = Instantiate(bulletPrefab);
        // ... use bullet
        Destroy(bullet, 1f);
    }
}
```

**Why It's Bad:**
- Instantiate is expensive (GameObject creation, component initialization)
- Destroy triggers immediate or delayed cleanup
- Generates garbage for GC
- No object reuse

**Detection:**
- Instantiate calls in Update loops
- Frequent Instantiate without pooling
- High Destroy call frequency

**Impact:** Critical

**Solution:**
```csharp
// Object pooling pattern
public class ObjectPool
{
    private Queue<GameObject> pool = new Queue<GameObject>();
    private GameObject prefab;

    public GameObject Get()
    {
        if (pool.Count > 0)
        {
            GameObject obj = pool.Dequeue();
            obj.SetActive(true);
            return obj;
        }
        return Instantiate(prefab);
    }

    public void Return(GameObject obj)
    {
        obj.SetActive(false);
        pool.Enqueue(obj);
    }
}
```

---

### 6. SendMessage / BroadcastMessage Usage

**Anti-Pattern:**
```csharp
void DamagePlayer()
{
    SendMessage("TakeDamage", 10); // Reflection-based, slow
}
```

**Why It's Bad:**
- Uses reflection (very slow)
- No compile-time safety
- Easy to break with refactoring
- No IDE support

**Detection:**
- Search for `SendMessage`, `BroadcastMessage`, `SendMessageUpwards`

**Impact:** Medium to High

**Solution:**
```csharp
// Use direct references
Player player;
player.TakeDamage(10);

// Or use UnityEvents
public UnityEvent<int> onDamage;
onDamage.Invoke(10);

// Or use C# events
public event Action<int> OnDamage;
OnDamage?.Invoke(10);
```

---

### 7. Resources.Load in Hot Paths

**Anti-Pattern:**
```csharp
void Update()
{
    Sprite icon = Resources.Load<Sprite>("UI/Icons/Health");
    // Use icon
}
```

**Why It's Bad:**
- Resources.Load is synchronous I/O
- Slow file system access
- No AssetBundle benefits
- Loads asset every time

**Detection:**
- Resources.Load calls in Update loops
- Frequent Resources.Load without caching

**Impact:** High

**Solution:**
```csharp
// Cache loaded resources
private Sprite healthIcon;

void Start()
{
    healthIcon = Resources.Load<Sprite>("UI/Icons/Health");
}

// Better: Use direct references or Addressables
[SerializeField] private Sprite healthIcon; // Assign in inspector

// Or use Addressables for runtime loading
async void Start()
{
    healthIcon = await Addressables.LoadAssetAsync<Sprite>("HealthIcon").Task;
}
```

---

### 8. Empty Update/FixedUpdate Methods

**Anti-Pattern:**
```csharp
void Update()
{
    // Empty or only contains commented code
}

void FixedUpdate()
{
    // TODO: Implement later
}
```

**Why It's Bad:**
- Unity still calls these methods every frame
- Overhead from managed-to-native calls
- Wastes CPU cycles

**Detection:**
- Search for empty Update/FixedUpdate/LateUpdate methods
- Methods with only comments

**Impact:** Low to Medium (scales with object count)

**Solution:**
```csharp
// Remove empty Unity callback methods entirely
// Unity only calls them if they exist
```

---

### 9. Coroutines for Simple Delays

**Anti-Pattern:**
```csharp
void Start()
{
    StartCoroutine(DelayedAction());
}

IEnumerator DelayedAction()
{
    yield return new WaitForSeconds(1f); // Creates garbage
    DoSomething();
}
```

**Why It's Bad (when overused):**
- WaitForSeconds creates garbage (prior to Unity 2017)
- Coroutine overhead for simple delays
- Hard to cancel or manage

**Detection:**
- Excessive coroutine usage for timing
- New WaitForSeconds every frame

**Impact:** Low to Medium

**Solution:**
```csharp
// Cache WaitForSeconds
private WaitForSeconds oneSecond = new WaitForSeconds(1f);

IEnumerator DelayedAction()
{
    yield return oneSecond; // Reuse
    DoSomething();
}

// Or use Invoke (cached internally)
void Start()
{
    Invoke(nameof(DoSomething), 1f);
}

// Or async/await (Unity 2021+)
async void Start()
{
    await Task.Delay(1000);
    DoSomething();
}
```

---

### 10. Physics Raycasts Without Layermasks

**Anti-Pattern:**
```csharp
void Update()
{
    Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
    if (Physics.Raycast(ray, out RaycastHit hit))
    {
        // Only care about enemies but checking everything
    }
}
```

**Why It's Bad:**
- Checks collision against all layers
- Unnecessary physics calculations
- Slower than layer-filtered raycasts

**Detection:**
- Physics.Raycast calls without LayerMask parameter
- Physics overlap checks without layer filtering

**Impact:** Medium

**Solution:**
```csharp
[SerializeField] private LayerMask enemyLayer;

void Update()
{
    Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
    if (Physics.Raycast(ray, out RaycastHit hit, Mathf.Infinity, enemyLayer))
    {
        // Only checks enemy layer
    }
}
```

---

## Architectural Anti-Patterns

### 11. God Objects / Manager Hell

**Anti-Pattern:**
```csharp
public class GameManager : MonoBehaviour
{
    // Manages everything!
    public void SpawnEnemy() { }
    public void UpdateUI() { }
    public void PlaySound() { }
    public void SaveGame() { }
    public void HandleInput() { }
    public void UpdateEconomy() { }
    // ... 50 more responsibilities
}
```

**Why It's Bad:**
- Violates Single Responsibility Principle
- Hard to test
- Hard to maintain
- Tight coupling
- Merge conflicts in teams

**Detection:**
- Classes with >500 lines
- Classes with 10+ public methods
- Class names ending in "Manager" with vague responsibilities

**Impact:** High (maintainability)

**Solution:**
```csharp
// Separate responsibilities
public class EnemySpawner : MonoBehaviour { }
public class UIController : MonoBehaviour { }
public class AudioManager : MonoBehaviour { }
public class SaveSystem { }
public class InputHandler : MonoBehaviour { }
public class Economy { }
```

---

### 12. Singleton Abuse

**Anti-Pattern:**
```csharp
public class Player : MonoBehaviour
{
    public static Player Instance; // Everything is a singleton!
    void Awake() { Instance = this; }
}

public class Enemy : MonoBehaviour
{
    public static Enemy Instance;
    void Awake() { Instance = this; }
}

// What if multiple enemies exist?
```

**Why It's Bad:**
- Singletons should be truly unique
- Creates hidden dependencies
- Hard to test
- Limits flexibility (can't have multiple)
- Global state problems

**Detection:**
- Static Instance fields in classes that could have multiple instances
- Excessive singleton usage (>5-10 in a project)

**Impact:** Medium (architecture)

**Solution:**
```csharp
// Only use singleton for truly unique managers
public class GameManager : MonoBehaviour
{
    public static GameManager Instance { get; private set; }

    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            DontDestroyOnLoad(gameObject);
        }
        else
        {
            Destroy(gameObject);
        }
    }
}

// For non-unique objects, use dependency injection or FindObjectOfType (cached)
```

---

### 13. Public Everything

**Anti-Pattern:**
```csharp
public class Player : MonoBehaviour
{
    public int health;
    public float speed;
    public Rigidbody rb;
    public List<Item> inventory;
    // All public - no encapsulation!
}
```

**Why It's Bad:**
- No encapsulation
- Anyone can modify state
- No validation possible
- Hard to debug unexpected changes
- Inspector pollution

**Detection:**
- Classes with >70% public fields
- No private or [SerializeField] usage

**Impact:** Medium (maintainability)

**Solution:**
```csharp
public class Player : MonoBehaviour
{
    [SerializeField] private int health;
    [SerializeField] private float speed;

    private Rigidbody rb;
    private List<Item> inventory = new List<Item>();

    public int Health
    {
        get => health;
        set => health = Mathf.Clamp(value, 0, maxHealth);
    }

    public void AddItem(Item item)
    {
        // Validation and logic
        inventory.Add(item);
    }
}
```

---

### 14. Direct Scene References

**Anti-Pattern:**
```csharp
public class GameManager : MonoBehaviour
{
    public GameObject player; // Drag from scene in inspector
    public Transform spawnPoint; // Drag from scene
}
```

**Why It's Bad:**
- Breaks prefab workflow
- Can't instantiate prefab in other scenes
- Scene-specific coupling
- Hard to reuse

**Detection:**
- Scene object references in prefabs
- RequireComponent for scene-specific objects

**Impact:** Medium

**Solution:**
```csharp
public class GameManager : MonoBehaviour
{
    private GameObject player;

    void Start()
    {
        // Find at runtime
        player = GameObject.FindGameObjectWithTag("Player");

        // Or use events/dependency injection
    }
}

// Better: Use ScriptableObject architecture
[CreateAssetMenu]
public class PlayerReference : ScriptableObject
{
    public GameObject Value { get; set; }
}
```

---

## Code Style Anti-Patterns

### 15. Magic Numbers

**Anti-Pattern:**
```csharp
void Update()
{
    if (health < 20)
    {
        speed = 5.5f;
        damage = 15;
    }
}
```

**Why It's Bad:**
- Numbers have no meaning
- Hard to maintain
- Difficult to balance
- No documentation

**Detection:**
- Hardcoded numbers in logic (except 0, 1, -1)
- No const or [SerializeField] for tunable values

**Impact:** Low (maintainability)

**Solution:**
```csharp
[Header("Health Settings")]
[SerializeField] private int lowHealthThreshold = 20;

[Header("Movement")]
[SerializeField] private float lowHealthSpeed = 5.5f;

[Header("Combat")]
[SerializeField] private int lowHealthDamage = 15;

void Update()
{
    if (health < lowHealthThreshold)
    {
        speed = lowHealthSpeed;
        damage = lowHealthDamage;
    }
}
```

---

### 16. Massive Switch Statements

**Anti-Pattern:**
```csharp
void HandleWeapon(WeaponType type)
{
    switch (type)
    {
        case WeaponType.Sword:
            // 50 lines
            break;
        case WeaponType.Bow:
            // 50 lines
            break;
        // ... 20 more cases
    }
}
```

**Why It's Bad:**
- Violates Open/Closed Principle
- Hard to extend
- Code duplication
- Hard to test

**Detection:**
- Switch statements with >5 cases
- Switch statements with complex logic in cases

**Impact:** Medium

**Solution:**
```csharp
// Use polymorphism
public abstract class Weapon
{
    public abstract void Attack();
}

public class Sword : Weapon
{
    public override void Attack() { /* Sword logic */ }
}

public class Bow : Weapon
{
    public override void Attack() { /* Bow logic */ }
}

// Or use Strategy pattern with ScriptableObjects
```

---

## Unity-Specific Anti-Patterns

### 17. Excessive Use of Resources Folder

**Anti-Pattern:**
```
Assets/
└── Resources/
    ├── Prefabs/       (500 prefabs)
    ├── Textures/      (1000 textures)
    ├── Audio/         (200 audio files)
    └── Everything/    (everything else)
```

**Why It's Bad:**
- Increases build time
- Increases build size (can't strip unused)
- Slow startup (Resources indexed at launch)
- Can't unload granularly
- Memory management issues

**Detection:**
- Large Resources folder (>100 assets)
- Assets that could be direct references

**Impact:** High

**Solution:**
```csharp
// Use direct references in inspector
[SerializeField] private GameObject prefab;

// Or use Addressables
using UnityEngine.AddressableAssets;

async void LoadAsset()
{
    var handle = Addressables.LoadAssetAsync<GameObject>("MyPrefab");
    await handle.Task;
    GameObject obj = handle.Result;
}

// Or use AssetBundles for runtime content
```

---

### 18. Using Update for Fixed Timestep Logic

**Anti-Pattern:**
```csharp
void Update()
{
    rb.AddForce(Vector3.forward * speed); // Physics in Update!
}
```

**Why It's Bad:**
- Update is framerate-dependent
- Physics should run in FixedUpdate
- Inconsistent behavior across machines

**Detection:**
- Physics operations in Update
- Rigidbody manipulation in Update

**Impact:** High (physics stability)

**Solution:**
```csharp
void FixedUpdate()
{
    rb.AddForce(Vector3.forward * speed); // Physics in FixedUpdate
}

void Update()
{
    // Input and visual updates here
    HandleInput();
}
```

---

### 19. Not Using Layer-Based Collision

**Anti-Pattern:**
```csharp
void OnCollisionEnter(Collision collision)
{
    if (collision.gameObject.CompareTag("Enemy"))
    {
        // Handle enemy collision
    }
}
```

**Why It's Bad:**
- Checks all collisions
- Tag comparison every collision
- Physics system calculates unnecessary collisions

**Detection:**
- No Layer-based collision matrix setup
- CompareTag in collision callbacks for filtering

**Impact:** Medium

**Solution:**
```csharp
// Edit → Project Settings → Physics → Layer Collision Matrix
// Disable unnecessary layer interactions

// Then use layers
[SerializeField] private LayerMask enemyLayer;

void OnCollisionEnter(Collision collision)
{
    if (enemyLayer == (enemyLayer | (1 << collision.gameObject.layer)))
    {
        // Is enemy layer
    }
}

// Or use OnTriggerEnter with layer checks
```

---

### 20. Ignoring Assembly Definitions

**Anti-Pattern:**
```
Assets/
└── Scripts/
    ├── 500 .cs files
    └── (no .asmdef files anywhere)
```

**Why It's Bad:**
- Every code change recompiles entire project
- Slow iteration times (can be 10x slower)
- No architectural boundaries enforced

**Detection:**
- Projects with >100 scripts and 0-1 assembly definitions
- Long compilation times

**Impact:** High (development speed)

**Solution:**
```
Assets/
└── Scripts/
    ├── Runtime/
    │   ├── Core/
    │   │   └── Game.Core.asmdef
    │   ├── Gameplay/
    │   │   └── Game.Gameplay.asmdef
    │   └── UI/
    │       └── Game.UI.asmdef
    └── Editor/
        └── Game.Editor.asmdef
```

---

## Detection Summary

### Automated Detection Script Patterns

```python
# Search patterns for static analysis
antipatterns = {
    "FindInUpdate": r"void\s+(Update|FixedUpdate|LateUpdate).*FindObjectOfType",
    "CameraMainInUpdate": r"void\s+(Update|FixedUpdate|LateUpdate).*Camera\.main",
    "GetComponentInUpdate": r"void\s+(Update|FixedUpdate|LateUpdate).*GetComponent",
    "StringConcatInLoop": r"(for|while).*\+=.*string",
    "EmptyUpdate": r"void\s+Update\(\)\s*{\s*}",
    "SendMessage": r"(SendMessage|BroadcastMessage|SendMessageUpwards)",
    "ResourcesLoad": r"Resources\.Load",
    "NoLayerMask": r"Physics\.Raycast\([^)]*\)\s*(?!.*LayerMask)",
    "PublicFields": r"public\s+[^c].*;\s*// Not const",
    "MagicNumbers": r"(if|while)\s*\(.*[0-9]{2,}",
}
```

## Priority Matrix

| Anti-Pattern | Performance Impact | Maintainability Impact | Priority |
|--------------|-------------------|------------------------|----------|
| FindObjectOfType in Update | Critical | Low | P0 |
| Instantiate/Destroy without pooling | Critical | Medium | P0 |
| String concat in loops | High | Low | P1 |
| Camera.main in Update | High | Low | P1 |
| Resources folder abuse | High | High | P1 |
| No assembly definitions | Medium | High | P1 |
| GetComponent in Update | Medium | Low | P2 |
| SendMessage usage | Medium | Medium | P2 |
| God objects | Low | Critical | P2 |
| Magic numbers | Low | High | P3 |
| Public everything | Low | Medium | P3 |
| Empty Update methods | Low | Low | P3 |

## References

- Unity Manual: Best Practice Guides
- Unity Learn: Performance Optimization
- Unity Profiler documentation
- C# Coding Conventions
