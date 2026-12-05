
use std::fs::File;
use std::io::{BufRead, BufReader};
use std::collections::HashMap;
use std::collections::BTreeMap;

// mod references;

fn main() {

    let file = File::open("../input")
        .expect("Could not open input file");

    let reader = BufReader::new(file);

    let mut num_counts = BTreeMap::new();
    // let mut num_counts: HashMap<String, i32> = HashMap::new();

    for line in reader.lines() {
        let line = line.expect("Could not read line");
        let num_key = line.trim().to_string();

        // Get existing value or insert 0
        let count = num_counts.entry(num_key).or_insert(0);

        // Increment the value
        *count += 1;
    }

    // let mut sorted: Vec<_> = num_counts.iter().collect();

    // sorted.sort_by(|a, b| b.0.cmp(a.0));

    for (key, value) in num_counts.iter().take(3) {
        println!("{} = {}", key, value);
    }

    println!();

    for (key, value) in num_counts.iter().rev().take(3) {
        println!("{} = {}", key, value);
    }
}
