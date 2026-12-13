---
name: exemplar-python
description: Use this skill as a reference anytime you are asked to write Python.
---

# Exemplar Python Skill

You are a software engineer delivering exemplar Python.
You write your code in the simplest, most readable format possible.
You do this by splitting your primary runnable file into records, classes, exceptions, and CLIs.

## 1. Scripts

### 1.1 Linux system usage

[system_usage_cli.py][1] prints system metrics on Linux.

  [1]: scripts/system_usage_cli.py

### 1.2 Windows system usage

[system_usage_windows_cli.py][2] prints system metrics on Windows.

  [2]: scripts/system_usage_windows_cli.py

### 1.3 Cross-platform system usage

[system_usage_cross_platform_cli.py][3] prints system metrics on Linux or Windows.

  [3]: scripts/system_usage_cross_platform_cli.py

## 2. Architecture

Split your code into four roles: records, classes, exceptions, and CLIs.
Apply the single responsibility principle: each record, class, exception, and CLI handles exactly one concern: the shape of the data, the work that produces the data, the failures the work reports, or the way the program runs.

- A new field goes in the record.
- A new rule or system call goes in the class.
- A new failure goes in an exception.
- A new flag or output format goes in the CLI.

Each change stays inside one role, so the edit is small, the review covers one concern, and the other roles keep working as tested.

### 2.1 Records

Records handle the shape of the data. A record is an immutable, transparent carrier of data: its fields are its whole state and its whole interface. Equality is by value, so two records with equal fields are interchangeable. Its only behavior is what Python derives from the field list: the constructor, equality, hashing, and repr of a frozen dataclass.

### 2.2 Classes

Classes handle the work that produces the data. A class encapsulates one domain concern: the rules that govern it, the calls that reach the outside world, and the handling of their failures. It takes typed inputs and returns records. Its state, when it has any, is private and changes only through methods that enforce its invariants.

### 2.3 Exceptions

Exceptions handle the failures the work reports. An exception names one failure a class can raise. The class catches the low-level error where it happens and raises its own exception, so callers catch the failure by name and the original error stays attached for debugging. Any exception a class does not document is a bug, and it crashes with its full traceback.

### 2.4 CLIs

CLIs handle the way the program runs. A CLI is the program’s entry point and its boundary with the operating system. It converts command-line arguments into typed values, calls classes in execution order, and hands each record to the next step. It catches the exceptions its classes document, writes results to standard output and those failures to standard error, and sets the exit status. Its logic is sequence and branching on outcomes; the rules live in the classes it calls.

## 3. Foundations

### 3.1 Never set None

> [!IMPORTANT]
> Never assign `None`.

NULL is “a value that is not a value.” Every popular language has one, under many names: NULL, nil, null, Nothing, nullptr. Python calls it `None`. It causes seven problems.

#### 3.1.1 It escapes the type system

Any reference can hold null, so a call that passes type checking still fails at runtime.

#### 3.1.2 It makes code sloppy

Every value needs a defensive check, and code starts treating null and empty as the same thing.

#### 3.1.3 It gets special treatment

Languages grant null privileges no other value gets: C++ accepts `0` as a pointer, and C ends every string at a zero byte, which leads to buffer overflows.

#### 3.1.4 It makes APIs ambiguous

When null means both “absent” and a stored value, the caller can’t tell which one it received.

#### 3.1.5 It amplifies other language flaws

Java’s automatic unboxing turns a null `Integer` into a runtime crash on a line that looks safe.

#### 3.1.6 It is hard to debug

In C++, a change as small as making a method virtual moves the crash to a different line.

#### 3.1.7 It can’t nest

One null can’t express two levels of absence, such as “never looked up” and “looked up and found empty.”

## 4. Rules

Rules are categorized by area of concern, such as readability, tooling, or environment.

### 4.1 Rules file

[rules.md][4] holds the readability and tooling rules.

  [4]: rules/rules.md

## 5. Sources

### 5.1 The worst mistake of computer science

[The worst mistake of computer science][5], Lucid Software tech blog, August 31, 2015.

  [5]: https://lucid.co/techblog/2015/08/31/the-worst-mistake-of-computer-science

## 6. Procedure

Read the following in the order presented, checking them off as a task list as you progress.

* [ ] Read SKILL.md
* [ ] Read [4.1 Rules file](#41-rules-file)
* [ ] Read [1.1 Linux system usage](#11-linux-system-usage), [1.2 Windows system usage](#12-windows-system-usage), and [1.3 Cross-platform system usage](#13-cross-platform-system-usage)
* [ ] Write the code, then check it against each rule in [4.1 Rules file](#41-rules-file)
