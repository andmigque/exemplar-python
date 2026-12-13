# Rules

## 1. Readability

### 1.1 Operate on record objects

#### 1.1.1 Print in main unless a valid computer science reason is given in comments.

#### 1.1.2 Use object oriented programming.

#### 1.1.3 Do not build a unix text processing pipeline.

### 1.2 Pure functions and side effects

#### 1.2.1 A pure function accepts input(s) and returns the same values for those input(s).

#### 1.2.2 A side effect operates on state external to the function.

#### 1.2.3 Separate pure functions from side effect functions.

### 1.3 Private methods

#### 1.3.1 Add a comment above each private method stating why it is private.

### 1.4 Main

#### 1.4.1 Main calls each method directly, in execution order.

### 1.5 Single point of change

#### 1.5.1 Don't write code that makes us change multiple places for one change.

## 2. Tooling

### 2.1 Docstrings

#### 2.1.1 Every function and method has an IDE-ready docstring: a summary line, then Args, Returns, and Raises.

#### 2.1.2 Private methods included.
