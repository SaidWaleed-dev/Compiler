# Mini Compiler Project

This is a complete Mini Compiler project built in Python. It is designed to be simple, beginner-friendly, and educational, making it perfect for a university/compiler construction assignment.

## Architecture

The compiler implements the following phases:
1. **Lexical Analysis (Lexer)**: Tokenizes the input source code into a stream of tokens.
2. **Syntax Analysis (Parser)**: Uses Recursive Descent Parsing to build an Abstract Syntax Tree (AST) based on our language's grammar.
3. **Semantic Analysis**: Traverses the AST to check for semantic correctness, including scope checking and type checking, using a **Symbol Table**.

*Note: The `ast` directory was named `ast_nodes` in the actual file system to prevent module collision with Python's built-in `ast` module.*

## Language Grammar (BNF/CFG)

```bnf
Program ::= Statement*
Statement ::= Declaration | Assignment | PrintStmt | IfStmt | Block
Declaration ::= ('int' | 'string') Identifier ';'
Assignment ::= Identifier '=' Expression ';'
PrintStmt ::= 'print' Expression ';'
IfStmt ::= 'if' '(' Expression ')' Block
Block ::= '{' Statement* '}'
Expression ::= Term (('+' | '-') Term)*
Term ::= Factor (('*' | '/') Factor)*
Factor ::= Integer | StringLiteral | Identifier | '(' Expression ')'
```

## Token Definitions

* **Keywords**: `int`, `string`, `print`, `if`
* **Identifiers**: `[a-zA-Z][a-zA-Z0-9]*`
* **Literals**: Integers (`[0-9]+`), Strings (`"..."`)
* **Operators**: `=`, `+`, `-`, `*`, `/`
* **Punctuation**: `;`, `(`, `)`, `{`, `}`

---

## How it Works: Step-by-Step

1. **How Lexer sends tokens to Parser**:
   The Lexer reads the raw text character by character. When the Parser needs to understand the structure, it repeatedly calls `lexer.get_next_token()`. The Lexer groups characters into meaningful "words" (Tokens) and returns them one at a time to the Parser.

2. **How Parser builds AST**:
   The Parser reads tokens and groups them into logical structures based on the Grammar. For example, if it sees an `int` token, it knows a variable declaration is coming. It creates a `VarDecl` AST node and attaches the variable's name and type to it. The entire program becomes a tree of these nodes (Abstract Syntax Tree).

3. **How Semantic Analyzer checks Symbol Table**:
   The Semantic Analyzer visits each node in the AST. When it visits a `VarDecl` node, it records the variable's name and type in the **Symbol Table**. When it visits an `Assign` node, it looks up the variable in the Symbol Table. If the variable isn't there, it throws an "Undefined Variable" error. If it is there, it checks if the assigned value type matches the variable's recorded type.

---

## How to Run & Test (طريقة التشغيل والاختبار)

To run the compiler and test all the example files automatically, open your terminal and execute:
```bash
python3 main.py
```

If you want to test a specific file, you can pass its path as an argument. For example:
```bash
python3 main.py examples/valid.mc
```

---

## Examples

### 1. Valid Program (`examples/valid.mc`)
```c
int a;
int b;
a = 10;
b = 20;
int result;
result = a + b * 2;
print result;

string msg;
msg = "Hello";
string name;
name = "World";
print msg + name;

if (result) {
    int inner;
    inner = 5;
    print inner;
}
```

### 2. Error: Redeclaration (`examples/error_redeclare.mc`)
```c
int x;
x = 5;
string x;
x = "Hello";
```
**Output**: `[COMPILER ERROR] Semantic Error on line 3: Variable 'x' is already declared in this scope.`

### 3. Error: Undefined Variable (`examples/error_undefined.mc`)
```c
int a;
a = 10;
b = 20;
print b;
```
**Output**: `[COMPILER ERROR] Semantic Error on line 3: Variable 'b' is not defined.`

### 4. Error: Type Mismatch (`examples/error_type.mc`)
```c
int age;
age = "Twenty";
```
**Output**: `[COMPILER ERROR] Semantic Error on line 2: Type mismatch. Cannot assign 'string' to 'int' variable 'age'.`

---

## Visualization Examples

### AST Visualization Example
For the code `int a; a = 5;`:
```text
Program
├── VarDecl(type='int', name='a')
└── Assign(name='a')
    └── Literal(value=5, type='int')
```

### Symbol Table Example
After running `int a; string name;`:
```json
{
  "a": "int",
  "name": "string"
}
```

---

## 5-Minute Presentation Script

**Slide 1: Introduction**
"Hello everyone! Today I will be presenting our Mini Compiler project. We designed a custom programming language and built a compiler in Python that covers Lexical Analysis, Syntax Analysis, and Semantic Analysis."

**Slide 2: Language Features**
"Our language is simple but powerful. It supports integer and string data types, arithmetic operations, variable assignments, print statements, and block scoping using if-statements."

**Slide 3: Phase 1 & 2 - Lexer and Parser**
"The first phase is the Lexer. It takes our raw source code and breaks it down into Tokens—like keywords, identifiers, and symbols. Next, the Parser takes these tokens and builds an Abstract Syntax Tree (AST). The AST represents the grammatical structure of our program. For example, an assignment statement becomes a tree node with the variable on the left and the expression on the right."

**Slide 4: Phase 3 - Semantic Analysis & Symbol Table**
"Finally, we pass the AST to the Semantic Analyzer. This phase ensures the code makes logical sense. It uses a Symbol Table to keep track of variables and their types. If you try to declare a variable twice, use an undeclared variable, or assign a string to an integer variable, our compiler catches it and throws a helpful error."

**Slide 5: Demonstration**
"Let me show you a quick demo. [Run `python3 main.py`]. As you can see, our valid program compiles successfully. But if we try to assign a string to an integer in our error file, the compiler stops and points out the exact line where the type mismatch happened. Thank you!"

---

## Common Viva / Interview Questions

**Q1: Why do we need an Abstract Syntax Tree (AST)?**
**A**: Tokens are just a flat list of words. An AST gives structure and hierarchy to the code, showing the relationship between different parts (like an expression inside an if-statement). It makes it much easier to analyze and translate the code in later phases.

**Q2: What is the purpose of the Symbol Table?**
**A**: The Symbol Table acts as the compiler's memory. It remembers what variables have been declared, their data types, and their scope. Without it, the compiler wouldn't know if a variable exists or if we are using the correct data type.

**Q3: How does your compiler handle block scoping (e.g., inside an `if` statement)?**
**A**: When the Semantic Analyzer enters a Block, it creates a *new* Symbol Table whose parent is the outer scope's Symbol Table. Variables declared inside the block go into the new table. When the block ends, that table is discarded, ensuring inner variables are not accessible outside.

**Q4: What is the difference between Syntax Errors and Semantic Errors?**
**A**: A Syntax Error happens when the code breaks the grammar rules (e.g., missing a semicolon or a parenthesis). A Semantic Error happens when the grammar is correct, but the logic doesn't make sense (e.g., multiplying a string, or using a variable that hasn't been declared).

**Q5: Why did you use Recursive Descent Parsing?**
**A**: Recursive descent is a top-down parsing technique that is very intuitive to write by hand. Each grammar rule maps directly to a function in our Parser class, making the code very clean and easy to explain.
