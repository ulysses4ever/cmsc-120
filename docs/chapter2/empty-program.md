# 2.1 An Empty Program

**Key terms:** method header, method body, keyword, compact source file

We begin with the simplest possible Java program — one that does nothing. You might not expect 
this to be very enlightening, but it will show you the technical infrastructure required for every 
Java program, regardless of its size or purpose.

A program is a sequence of instructions, but instructions in Java are not freestanding — they 
must occur within a method. The entry point to a Java application is a special method named `main`, 
which always looks exactly like this:

```java
void main() {

}
```

The first line is the **method header**, and the **method body** (here empty) follows, enclosed in 
curly braces.

The word `void` is a **keyword** — a reserved words with specific meanings 
in the language. The original release of Java defined 47 keywords, and recent versions define 51, 
with an additional 17 contextually reserved — that is, reserved only in specific contexts.

The meaning of the parentheses in the header will become clear later; for 
now, it suffices to know that the `main` method is always written the way you see it here. Java is 
case sensitive, so pay close attention to capitalization — `main` and `void` are written entirely 
in lowercase, for example.

The `main` method can be compiled in isolation: a file that consists of nothing but methods, with
`main` among them, is a **compact source file**, and it is a complete program. In Java, methods 
belong to classes, and Java takes care of this for us: it places the methods of a compact source 
file in a class that it creates behind the scenes, so there is no class for us to write.

In general, classes define blueprints for creating objects: they specify the attributes and methods 
that characterize those objects. However, there is an exception to this general scheme. A program 
that consists only of methods needs no blueprint, and the class that Java creates for it serves only 
as a container for those methods.

To write a program in Java, then, is to write a `main` method containing the instructions to be 
executed. The preceding code fragment represents a complete Java program: a compact source file with 
an empty `main` method.
