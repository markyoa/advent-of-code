
pub fn run() {
    println!("\n========== 1. VARIABLES ==========");

    let a = 10;
    let b = a;

    println!("a = {}", a);
    println!("b = {}", b);

    // a is immutable, so we cannot do: a = 20;


    println!("\n========== 2. MUTABLE VARIABLES ==========");

    let mut a = 10;

    println!("Before: a = {}", a);

    a = 20;

    println!("After:  a = {}", a);


    println!("\n========== 3. COPY ==========");

    let a = 100;
    let b = a; // i32 implements Copy

    println!("a = {}", a);
    println!("b = {}", b);

    // Both are valid because i32 is copied.


    println!("\n========== 4. MOVE ==========");

    let a = String::from("Hello Rust");
    let b = a; // Ownership moves to b

    // println!("{}", a); // ERROR: a was moved

    println!("b = {}", b);


    println!("\n========== 5. IMMUTABLE REFERENCES (&) ==========");

    let a = 50;
    let b = &a;

    println!("a = {}", a);
    println!("b = {}", b);
    println!("Value through b = {}", *b);

    println!("Address of a = {:p}", &a);
    println!("Address stored in b = {:p}", b);


    println!("\n========== 6. MUTABLE REFERENCES (&mut) ==========");

    let mut a = 10;

    let b = &mut a;

    println!("Before: b = {}", b);

    *b = 99;

    println!("After:  b = {}", b);
    println!("Original a = {}", a);


    println!("\n========== 7. DIRECT REFERENCES a AND b ==========");

    let a = 10;
    let b = &a;

    println!("a = {}", a);
    println!("b = {}", b);
    println!("*b = {}", *b);

    println!("Address of a: {:p}", &a);
    println!("Address in b: {:p}", b);


    println!("\n========== 8. TWO REFERENCES TO SAME VALUE ==========");

    let a = 200;

    let b = &a;
    let c = &a;

    println!("a = {}", a);
    println!("b = {}", b);
    println!("c = {}", c);

    println!("b address = {:p}", b);
    println!("c address = {:p}", c);


    println!("\n========== 9. MUTABLE REFERENCE FUNCTION ==========");

    let mut a = 5;

    println!("Before function: a = {}", a);

    change_value(&mut a);

    println!("After function: a = {}", a);


    println!("\n========== 10. REFERENCE FUNCTION ==========");

    let a = 500;

    print_value(&a);
    println!("Original a still exists: {}", a);


    println!("\n========== END ==========");
}

fn change_value(b: &mut i32) {
    *b = 999;
    println!("Inside function: b = {}", b);
}

fn print_value(b: &i32) {
    println!("Inside function: b = {}", b);
    println!("Dereferenced b = {}", *b);
}

