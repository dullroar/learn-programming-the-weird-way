# v01 record: two technical claims checked

si-045: wrong

si-046: wrong

## SI-045: "PCRE2 JIT does not support callouts"

Documents read:

- pcre2jit man page, section "Unsupported options and pattern items", pcre.org
- pcre2jit man page, section "Controlling the JIT stack", pcre.org
- pcre2callout man page, section "The callout interface", pcre.org
- the entry program `src/regex-pcre2/timecards.c` (local)

Quotes:

- pcre2jit: "The only unsupported pattern items are \C (match a single data unit) when running in a UTF mode, and a callout immediately before an assertion condition in a conditional group."
- pcre2callout: callouts apply "to both normal, DFA, and JIT matching"; "callout_flags" is "always zero ... when JIT is being used".

Reasoning:

- The PCRE2 documentation lists callouts as supported under JIT.
- One narrow case is unsupported: a callout immediately before an assertion condition in a conditional group. In that case matching falls back to the interpreter.
- JIT also does not set the `callout_flags` bits (always zero), and the pcre2jit page says that a callout function can start a second match only with a different JIT stack.
- The entry program never calls `pcre2_jit_compile`, so it uses the interpreter. Its pattern has no conditional group, so the claim "the JIT cannot run these callouts" is not true for it.
- The wording of the book contradicts the documentation. (I did not test with JIT on the sandbox version; the statement does not need that test.)
- I did not read a pcre2test or pcre2grep page for this claim. The pcre2callout page says pcre2test shows the callout flag bits only with the `callout_extra` modifier. This changes nothing here.

Corrected sentences (a true reason for the choice: the program wants the interpreter, so that each callout runs in the order of the pattern, and the program does not use the JIT):

1. `lessons/languages/regex.md`, line 67.
   Old: "and avoids the JIT, which does not support callouts."
   New: "and does not use the JIT. The JIT does run callouts, but it reports less to the callout function, and the interpreter is the simpler engine to read."

   Shorter option, if you want no claim about the JIT: "and does not use the JIT, so the interpreter runs every callout in the order of the pattern."

2. `lessons/languages/regex.md`, line 119.
   Old: "PCRE2 JIT does not support callouts; flags can change whether callouts fire."
   New: "PCRE2 flags can change whether callouts fire: the optimizer can skip callout points unless you switch it off. The JIT runs callouts, but with fewer details in the callout block."

3. `src/regex-pcre2/timecards.c`, line 83 (a comment in the program; the plan forbids changes to `src/` except the README, so pass this to the owner of that file).
   Old: "(No JIT: PCRE2's JIT does not support callouts.)"
   New: "(No JIT: the interpreter is used, and it runs every callout in order.)"

4. `src/regex-pcre2/README.md`, line 104. The text "It also does **not** use the PCRE2 JIT. It uses the interpreter, which runs every callout in order." is correct and needs no change.

## SI-046: "C# lets you mix the two in an initializer. JavaScript does not."

Documents read:

- C# language specification, section 13.9.4 "The for statement", learn.microsoft.com
- ECMAScript specification (ECMA-262), sections "Comma Operator", "The for Statement", tc39.es (grammar read from the public spec source)

Quotes:

- C#: `for_initializer : local_variable_declaration | statement_expression_list ;` and `statement_expression_list : statement_expression (',' statement_expression)*`.
- ECMAScript: `Expression : AssignmentExpression | Expression , AssignmentExpression`; and `for ( var VariableDeclarationList ; ... )`, `for ( LexicalDeclaration ... )`, `for ( Expression? ; ... )`.

Reasoning:

- In C# the initializer is a declaration OR a list of statement expressions. It cannot be both. C# has no comma operator, and the comma in `int a = 1, b = 2` separates declarators.
- In JavaScript the initializer is also one of three forms: an expression, `var` declarations, or a `let`/`const` declaration. It cannot be a declaration followed by expressions. In a declaration the comma starts the next declarator.
- JavaScript has the comma operator, so a comma expression (in parentheses, or inside an arrow function body) can be the value of one declarator. The grammar of an Initializer is `= AssignmentExpression`, and an AssignmentExpression cannot hold a bare comma expression.
- So neither language "mixes" the two in an initializer, and the sentence is wrong in both halves. What differs: C# can use a list of statement expressions (calls, assignments) instead of a declaration; JavaScript has an operator that turns a list of expressions into one expression.
- The paragraph and the entry (`src/javascript/README.md`, table row "The anonymous object is the one declaration") teach this: after a `let` declaration the comma starts the next declarator, so the entry wraps the finish in an arrow function that uses the comma operator.

Corrected sentence:

1. `lessons/languages/javascript.md`, line 50.
   Old: "- **The comma has two meanings.** In a declaration it separates declarators. In an expression it is an operator. C# lets you mix the two in an initializer. JavaScript does not."
   New: "- **The comma has two meanings.** In a declaration it separates declarators. In an expression it is an operator. A `for` initializer is one declaration or an expression, never both, so after a `let` the comma starts the next declarator. JavaScript has the comma operator, so the initializer here wraps its steps in parentheses and an arrow function. C# has no comma operator: its initializer is a declaration or a list of statements."

`src/javascript/README.md` line 152 and line 103 are correct and need no change.
