//! `hnaddr`: a small tool for the proposed text grammar of Hypernet addresses. PROPOSAL ONLY.
//!
//! hnaddr check <address>   say if the text is an address, and give its facts
//! hnaddr parent <address>  print the parent address
//! hnaddr sort              read addresses from standard input, one on each line; print them in the order
//!                          of addresses. Equal lines stay.
//! hnaddr tree              read addresses from standard input; print each full address one time, with two
//!                          spaces for each component after the first. A parent that is not in the input
//!                          is printed with the note "(not in the input)".
//!
//! Each start prints one warning line to the error output.
//!
//! A line must be exactly an address (the tag `ha:` is permitted). A space in a line is an error. A line
//! with no characters is ignored.

use hypernet_address::Address;
use std::collections::BTreeSet;
use std::io::{self, BufRead};
use std::process::ExitCode;

fn read_all() -> Result<Vec<Address>, String> {
    let mut v = Vec::new();
    for (n, line) in io::stdin().lock().lines().enumerate() {
        let line = line.map_err(|e| e.to_string())?;
        if line.is_empty() {
            continue;
        }
        v.push(line.parse::<Address>().map_err(|e| format!("line {}: `{}`: {}", n + 1, line, e))?);
    }
    v.sort();
    Ok(v)
}

fn one(s: &str) -> Result<Address, String> {
    s.parse().map_err(|e| format!("not an address: {e}"))
}

fn run() -> Result<(), String> {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match args.iter().map(String::as_str).collect::<Vec<_>>().as_slice() {
        ["check", s] => {
            let a = one(s)?;
            println!("address:    {a}");
            println!("kind:       {}", if a.is_link() { "link" } else { "object" });
            println!("components: {}", a.depth());
            match a.parent() {
                Some(p) => println!("parent:     {p}"),
                None => println!("parent:     none"),
            }
            Ok(())
        }
        ["parent", s] => match one(s)?.parent() {
            Some(p) => {
                println!("{p}");
                Ok(())
            }
            None => Err("an address of one component has no parent".into()),
        },
        ["sort"] => {
            for a in read_all()? {
                println!("{a}");
            }
            Ok(())
        }
        ["tree"] => {
            let given: BTreeSet<Address> = read_all()?.into_iter().collect();
            let mut all = given.clone();
            for a in &given {
                let mut p = a.parent();
                while let Some(x) = p {
                    p = x.parent();
                    all.insert(x);
                }
            }
            for a in &all {
                let note = if given.contains(a) { "" } else { "  (not in the input)" };
                println!("{}{}{}", "  ".repeat(a.depth() - 1), a, note);
            }
            Ok(())
        }
        _ => Err("use: hnaddr check <address> | parent <address> | sort | tree".into()),
    }
}

fn main() -> ExitCode {
    eprintln!("hnaddr: proposal only, not accepted; do not use these values as database identifiers");
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            eprintln!("hnaddr: {e}");
            ExitCode::FAILURE
        }
    }
}
