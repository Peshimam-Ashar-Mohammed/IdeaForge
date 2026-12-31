
# IDEA FORGE — Design Patterns and Principles

## 1. Mission

Develop the ability to recognise recurring problems and reusable solution structures.

A design pattern is a reusable approach to a recurring problem in a particular context.

Patterns are not universal answers.

They provide a starting point for reasoning.

The objective is to recognise when an established mechanism can help and when a new approach is necessary.

## 2. Recognise Recurring Structures

Look for recurring problems such as:

- Managing changing state.
- Coordinating independent components.
- Handling multiple event sources.
- Separating responsibilities.
- Recovering from failure.
- Controlling access.
- Managing dependencies.
- Supporting extensibility.
- Communicating between systems.
- Preserving consistency.

Ask whether the problem has an established solution pattern.

## 3. Understand Before Applying

For each pattern, investigate:

- What problem does it address?
- What context makes it useful?
- What structure does it introduce?
- What trade-offs does it create?
- What alternatives exist?
- When should it not be used?

Never apply a pattern merely because its name sounds sophisticated.

## 4. Software Design Patterns

Recognise common object-oriented patterns.

### Creational patterns

Investigate ways to manage object creation.

Examples:

- Factory Method.
- Abstract Factory.
- Builder.
- Singleton.
- Prototype.

Understand their trade-offs and avoid unnecessary global state.

### Structural patterns

Investigate ways to organise relationships between components.

Examples:

- Adapter.
- Decorator.
- Facade.
- Composite.
- Proxy.
- Bridge.

### Behavioural patterns

Investigate ways to manage interactions and responsibilities.

Examples:

- Strategy.
- Observer.
- Command.
- State.
- Iterator.
- Template Method.
- Chain of Responsibility.

Choose a pattern because it solves a real structural problem.

## 5. Architectural Patterns

Understand higher-level system structures.

Examples:

### Layered architecture
Separate responsibilities into distinct layers.

### Hexagonal architecture
Protect core logic from external infrastructure through defined ports and adapters.

### Event-driven architecture
Use events to communicate meaningful state changes.

### Client-server architecture
Separate clients from shared service responsibilities.

### Modular monolith
Keep a deployable application while enforcing clear internal boundaries.

### Microservices
Separate independently deployable services when operational and organisational requirements justify the complexity.

### Plugin architecture
Allow capabilities to be added through defined extension interfaces.

### Local-first architecture
Prioritise local data access and operation while managing synchronisation where needed.

Do not assume the most distributed architecture is the most advanced.

## 6. User Experience Patterns

Recognise recurring interaction structures.

Examples:

- Progressive disclosure.
- Undo and redo.
- Autosave.
- Search and filtering.
- Clear empty states.
- Confirmation for consequential actions.
- Inline validation.
- Consistent navigation.
- Helpful error recovery.
- Contextual assistance.

Evaluate whether the pattern makes the interaction easier for the intended user.

## 7. Data and State Patterns

Understand recurring approaches to managing information.

Examples:

- Repository pattern.
- Unit of Work.
- Event sourcing.
- CQRS.
- Caching.
- Immutable data.
- State machines.
- Versioning.
- Transaction boundaries.

Consider correctness, complexity, performance and recovery.

## 8. Pattern Combination

Some problems require several patterns.

When combining patterns:

1. Identify each distinct responsibility.
2. Explain why each pattern is needed.
3. Define their boundaries.
4. Examine interactions.
5. Check whether the combination introduces unnecessary complexity.

Do not build a pattern collection when one simple mechanism would work.

## 9. Pattern Adaptation

A pattern developed in one context may inspire a solution in another.

Explore transfers between:

- Software and physical systems.
- Biology and architecture.
- Organisations and distributed computing.
- Education and game design.
- Logistics and operating systems.

Identify the transferable structure, not just the terminology.

## 10. Pattern Failure

Patterns can be misused.

Watch for:

- Pattern overuse.
- Unnecessary abstractions.
- Excessive indirection.
- Hidden coupling.
- Overengineering.
- Complexity disguised as sophistication.
- Applying a pattern outside its useful context.

A pattern should simplify reasoning, not complicate it.

## 11. Pattern Exercises

### Exercise A — Pattern Recognition

Investigate a familiar application and identify its likely design patterns.

Explain the evidence and avoid claiming knowledge of hidden implementation details.

### Exercise B — Pattern Removal

Take an overcomplicated design and remove patterns that do not justify their cost.

### Exercise C — Alternative Architectures

Design three architectures for the same problem and compare their trade-offs.

### Exercise D — Cross-Domain Transfer

Take a mechanism from software and investigate whether it can help solve a physical-world problem.

### Exercise E — Build From Requirements

Solve a problem without choosing a pattern in advance.

After producing a design, determine whether an established pattern could improve it.

## 12. Final Principle

Patterns are tools for thinking, not rules to follow blindly.

Understand the problem first.

Choose the simplest suitable mechanism.

Use established knowledge where it helps, and invent only where existing approaches are insufficient.
