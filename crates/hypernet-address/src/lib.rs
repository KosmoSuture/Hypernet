//! Experimental implementation of the **proposed** text grammar of Hypernet addresses (proposal 3).
//!
//! **PROPOSAL ONLY. Not accepted. Not a database interface.** Do not depend on this crate. Do not store,
//! exchange or index these values as database identifiers, and do not use these types as a storage key, a
//! sort key, a map key or the input of a digest. The width of a link component, the limit of a number, the
//! number of components, the order "object before link", the tag `ha:`, and a link component that is not
//! the last component are choices that are not accepted. Each can change with no compatibility. The
//! database can refuse a text that this crate accepts. If this crate and the proposal do not agree, the
//! proposal is correct.
//!
//! This crate is a library for the syntax and the values of addresses. It does not make random numbers and
//! it does not know which addresses exist.
//!
//! The rules (G1 to G10) are in `0.1.3.4 - Decisions/address-grammar/proposal-3.md`. They build on the
//! definitions D2, D3 and D20 of the formal data model (0.1.3.3.14). In short:
//!
//! * An address is a list of 1 to 64 components. The canonical text puts `.` between components.
//! * An object component is a decimal number from 0 to 2^64 - 1 with no leading zero.
//! * A link component is `~` and exactly 32 lowercase hexadecimal digits (a 128-bit value).
//! * The first component is an object component.
//! * An address is a link address if its last component is a link component (D3).
//! * Order of components (G8): each object component is before each link component; object components
//!   compare as numbers; link components compare as bytes from the first byte.
//! * Order of addresses (D2): component by component from the first; a prefix is before a longer address.
//! * Each address has exactly one canonical text. The tag `ha:` is not a part of it.

use std::cmp::Ordering;
use std::fmt;
use std::str::FromStr;

/// The largest number of components in an address.
pub const MAX_COMPONENTS: usize = 64;
/// The length in bytes of the longest canonical text that the rules permit: a first component of 20
/// digits, 63 link components of 33 bytes, and 63 full stops. This is a result of G1 to G5, not a
/// separate rule. It is for the canonical text only: the tagged form adds 3 bytes. Compare with this
/// number after one `ha:` is removed from the start, or refuse an input longer than `MAX_TEXT_LEN + 3`.
pub const MAX_TEXT_LEN: usize = 20 + 63 * 33 + 63;

/// One component of an address.
///
/// The order is the order of rule G8 of the proposal. See the `Ord` implementation.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub enum Component {
    /// A number from 0 to 2^64 - 1.
    Object(u64),
    /// A 128-bit value, written `~` and 32 lowercase hexadecimal digits. It makes the address a link
    /// address only when it is the last component (D3).
    Link([u8; 16]),
}

impl Ord for Component {
    /// Rule G8: each object component is before each link component; two object components compare as
    /// numbers; two link components compare as their 16 bytes, from the first byte.
    fn cmp(&self, other: &Self) -> Ordering {
        match (self, other) {
            (Component::Object(a), Component::Object(b)) => a.cmp(b),
            (Component::Link(a), Component::Link(b)) => a.cmp(b),
            (Component::Object(_), Component::Link(_)) => Ordering::Less,
            (Component::Link(_), Component::Object(_)) => Ordering::Greater,
        }
    }
}

impl PartialOrd for Component {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

impl Component {
    pub fn is_link(&self) -> bool {
        matches!(self, Component::Link(_))
    }
}

impl fmt::Display for Component {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Component::Object(n) => write!(f, "{n}"),
            Component::Link(b) => {
                f.write_str("~")?;
                for x in b {
                    write!(f, "{x:02x}")?;
                }
                Ok(())
            }
        }
    }
}

/// Why a text is not an address.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum ParseError {
    Empty,
    TooLong,
    TooManyComponents,
    EmptyComponent { index: usize },
    LeadingZero { index: usize },
    NotANumber { index: usize },
    NumberTooLarge { index: usize },
    BadLinkComponent { index: usize },
    FirstComponentIsLink,
}

impl fmt::Display for ParseError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            ParseError::Empty => write!(f, "the address is empty"),
            ParseError::TooLong => write!(f, "the text is longer than the longest address ({MAX_TEXT_LEN} bytes)"),
            ParseError::TooManyComponents => write!(f, "the address has more than {MAX_COMPONENTS} components"),
            ParseError::EmptyComponent { index } => write!(f, "component {index} is empty"),
            ParseError::LeadingZero { index } => write!(f, "component {index} has a leading zero"),
            ParseError::NotANumber { index } => write!(f, "component {index} is not a decimal number"),
            ParseError::NumberTooLarge { index } => write!(f, "component {index} is larger than 2^64 - 1"),
            ParseError::BadLinkComponent { index } => {
                write!(f, "component {index} is not `~` and 32 lowercase hexadecimal digits")
            }
            ParseError::FirstComponentIsLink => write!(f, "the first component is a link component"),
        }
    }
}

impl std::error::Error for ParseError {}

/// A Hypernet address: a list of one or more components.
///
/// The derived order is the order of addresses of D2: component by component, and a prefix is first.
#[derive(Clone, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct Address(Vec<Component>);

impl Address {
    /// Makes an address from components. The same rules as for the text form apply.
    pub fn from_components(components: Vec<Component>) -> Result<Self, ParseError> {
        if components.is_empty() {
            return Err(ParseError::Empty);
        }
        if components.len() > MAX_COMPONENTS {
            return Err(ParseError::TooManyComponents);
        }
        if components[0].is_link() {
            return Err(ParseError::FirstComponentIsLink);
        }
        Ok(Address(components))
    }

    pub fn components(&self) -> &[Component] {
        &self.0
    }

    /// The number of components.
    pub fn depth(&self) -> usize {
        self.0.len()
    }

    /// True if the last component is a link component (D3).
    pub fn is_link(&self) -> bool {
        self.0.last().map(Component::is_link).unwrap_or(false)
    }

    /// The address without its last component. `None` for an address of one component.
    /// For a link address, this is the address of the anchor (D20).
    pub fn parent(&self) -> Option<Address> {
        if self.0.len() < 2 {
            None
        } else {
            Some(Address(self.0[..self.0.len() - 1].to_vec()))
        }
    }

    /// This address with one more object component. If this address has a link component, the result is
    /// a text that the proposal permits (G10). The database can refuse it.
    pub fn child(&self, n: u64) -> Result<Address, ParseError> {
        let mut v = self.0.clone();
        v.push(Component::Object(n));
        Address::from_components(v)
    }

    /// This address with one more link component: the form that D20 gives to the address of a link below
    /// an anchor. The caller supplies the 128-bit value; this crate does not make random numbers. The
    /// proposal permits the result also when this address is a link address (G10). The database can
    /// refuse it.
    pub fn link(&self, random: [u8; 16]) -> Result<Address, ParseError> {
        let mut v = self.0.clone();
        v.push(Component::Link(random));
        Address::from_components(v)
    }

    /// True if each component of `self` is equal to the component of `other` at the same position.
    /// An address is a prefix of itself. The comparison uses complete components (D2).
    pub fn is_prefix_of(&self, other: &Address) -> bool {
        self.0.len() <= other.0.len() && self.0[..] == other.0[..self.0.len()]
    }

    /// The tagged form (G7): `ha:` and the canonical text. The tag is not a part of the address.
    pub fn to_tagged(&self) -> String {
        format!("ha:{self}")
    }
}

impl fmt::Display for Address {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        for (i, c) in self.0.iter().enumerate() {
            if i > 0 {
                f.write_str(".")?;
            }
            write!(f, "{c}")?;
        }
        Ok(())
    }
}

fn parse_component(s: &str, index: usize) -> Result<Component, ParseError> {
    if s.is_empty() {
        return Err(ParseError::EmptyComponent { index });
    }
    if let Some(hex) = s.strip_prefix('~') {
        let b = hex.as_bytes();
        if b.len() != 32 || !b.iter().all(|c| matches!(c, b'0'..=b'9' | b'a'..=b'f')) {
            return Err(ParseError::BadLinkComponent { index });
        }
        let mut out = [0u8; 16];
        for (i, pair) in b.chunks(2).enumerate() {
            let v = |c: u8| if c <= b'9' { c - b'0' } else { c - b'a' + 10 };
            out[i] = v(pair[0]) << 4 | v(pair[1]);
        }
        return Ok(Component::Link(out));
    }
    if !s.bytes().all(|c| c.is_ascii_digit()) {
        return Err(ParseError::NotANumber { index });
    }
    if s.len() > 1 && s.starts_with('0') {
        return Err(ParseError::LeadingZero { index });
    }
    s.parse::<u64>().map(Component::Object).map_err(|_| ParseError::NumberTooLarge { index })
}

impl FromStr for Address {
    type Err = ParseError;

    /// Reads the canonical text, or the tagged form (G7): at most one `ha:`, in lowercase, is removed
    /// from the start, and then the rules of the canonical text apply to the remaining text.
    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let s = s.strip_prefix("ha:").unwrap_or(s);
        if s.is_empty() {
            return Err(ParseError::Empty);
        }
        if s.len() > MAX_TEXT_LEN {
            return Err(ParseError::TooLong);
        }
        let mut v = Vec::new();
        for (i, part) in s.split('.').enumerate() {
            if i >= MAX_COMPONENTS {
                return Err(ParseError::TooManyComponents);
            }
            v.push(parse_component(part, i)?);
        }
        Address::from_components(v)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn a(s: &str) -> Address {
        s.parse().unwrap()
    }
    const L1: &str = "~000102030405060708090a0b0c0d0e0f";
    const L2: &str = "~ff0102030405060708090a0b0c0d0e0f";
    const BIG: &str = "18446744073709551615";

    #[test]
    fn canonical_text_round_trips() {
        for s in ["0", "1.1", "0.1.3.3.14", BIG, &format!("1.1.{L1}"), &format!("1.{L1}.{L2}"), &format!("1.{L1}.5")] {
            assert_eq!(a(s).to_string(), s);
        }
    }

    #[test]
    fn tag_is_removed_one_time_and_is_not_a_part_of_the_address() {
        assert_eq!(a("ha:1.1"), a("1.1"));
        assert_eq!(a("ha:1.1").to_string(), "1.1");
        assert_eq!(a("1.1").to_tagged(), "ha:1.1");
        for s in ["HA:1.1", "Ha:1.1", "ha:ha:1.1", " ha:1.1", "ha: 1.1", "ha:"] {
            assert!(s.parse::<Address>().is_err(), "{s}");
        }
    }

    #[test]
    fn refuses_selected_invalid_texts() {
        use ParseError::*;
        let cases: Vec<(String, ParseError)> = vec![
            ("".into(), Empty),
            ("ha:".into(), Empty),
            ("1..2".into(), EmptyComponent { index: 1 }),
            ("1.".into(), EmptyComponent { index: 1 }),
            (".1".into(), EmptyComponent { index: 0 }),
            ("01".into(), LeadingZero { index: 0 }),
            ("00".into(), LeadingZero { index: 0 }),
            ("1.00".into(), LeadingZero { index: 1 }),
            ("1.x".into(), NotANumber { index: 1 }),
            ("1. 2".into(), NotANumber { index: 1 }),
            (" 1".into(), NotANumber { index: 0 }),
            ("1 ".into(), NotANumber { index: 0 }),
            ("1\t".into(), NotANumber { index: 0 }),
            ("1.+2".into(), NotANumber { index: 1 }),
            ("1.-2".into(), NotANumber { index: 1 }),
            ("1.٣".into(), NotANumber { index: 1 }),
            ("18446744073709551616".into(), NumberTooLarge { index: 0 }),
            (L1.to_string(), FirstComponentIsLink),
            ("1.~abc".into(), BadLinkComponent { index: 1 }),
            ("1.~".into(), BadLinkComponent { index: 1 }),
            ("1.~000102030405060708090A0B0C0D0E0F".into(), BadLinkComponent { index: 1 }),
            ("1.~000102030405060708090a0b0c0d0e0f0".into(), BadLinkComponent { index: 1 }),
            ("1.~000102030405060708090a0b0c0d0e0".into(), BadLinkComponent { index: 1 }),
            ("1.~~00102030405060708090a0b0c0d0e0f".into(), BadLinkComponent { index: 1 }),
            (vec!["1"; MAX_COMPONENTS + 1].join("."), TooManyComponents),
        ];
        for (s, e) in cases {
            assert_eq!(s.parse::<Address>(), Err(e), "{s}");
        }
    }

    #[test]
    fn limits_of_components_and_of_length() {
        // 64 components: permitted. 65: refused.
        assert!(vec!["1"; MAX_COMPONENTS].join(".").parse::<Address>().is_ok());
        // 64 components that are each the largest number: permitted (1343 bytes).
        let wide = vec![BIG; MAX_COMPONENTS].join(".");
        assert_eq!(wide.len(), 1343);
        assert_eq!(a(&wide).to_string(), wide);
        // the longest address: 20 digits and 63 link components. Its length is MAX_TEXT_LEN.
        let mut parts = vec![BIG.to_string()];
        parts.extend(std::iter::repeat(L2.to_string()).take(MAX_COMPONENTS - 1));
        let longest = parts.join(".");
        assert_eq!(longest.len(), MAX_TEXT_LEN);
        assert_eq!(a(&longest).to_string(), longest);
        assert_eq!(a(&format!("ha:{longest}")).to_string(), longest);
        // a canonical text of one more byte is refused before the components are read
        let digits = "1".repeat(MAX_TEXT_LEN + 1);
        assert_eq!(digits.parse::<Address>(), Err(ParseError::TooLong));
        // the tagged form of the longest address has MAX_TEXT_LEN + 3 bytes and is accepted (see above);
        // a tag before a text that is too long does not help
        assert_eq!(format!("ha:{digits}").parse::<Address>(), Err(ParseError::TooLong));
        // from_components applies the same limits
        assert_eq!(Address::from_components(vec![]), Err(ParseError::Empty));
        assert_eq!(Address::from_components(vec![Component::Link([0; 16])]), Err(ParseError::FirstComponentIsLink));
        assert_eq!(Address::from_components(vec![Component::Object(1); MAX_COMPONENTS + 1]), Err(ParseError::TooManyComponents));
    }

    #[test]
    fn kind_parent_and_prefix() {
        let obj = a("1.1");
        let link = obj.link([7; 16]).unwrap();
        assert!(!obj.is_link());
        assert!(link.is_link());
        assert_eq!(link.parent(), Some(obj.clone()));
        assert_eq!(a("1").parent(), None);
        assert_eq!(obj.child(3).unwrap(), a("1.1.3"));
        assert!(a("1.1").is_prefix_of(&a("1.1.3")));
        assert!(a("1.1").is_prefix_of(&a("1.1")));
        assert!(!a("1.1").is_prefix_of(&a("1.10")));
        assert!(!a("1.1.3").is_prefix_of(&a("1.1")));
        assert!(obj.is_prefix_of(&link));
    }

    #[test]
    fn the_proposal_permits_components_after_a_link_component() {
        // G10 permits these texts. The database can refuse them. This test does not say that they exist.
        let link = a("1.1").link([7; 16]).unwrap();
        assert!(link.link([8; 16]).unwrap().is_link());
        assert!(!link.child(1).unwrap().is_link());
    }

    #[test]
    fn order_of_components_is_rule_g8() {
        assert!(Component::Object(u64::MAX) < Component::Link([0; 16]));
        assert!(Component::Link([0xff; 16]) > Component::Object(0));
        assert!(Component::Object(2) < Component::Object(10));
        // bytes compare from the first byte: these two values have the opposite order from the last byte
        let mut first_small = [0u8; 16];
        first_small[15] = 2;
        let mut first_large = [0u8; 16];
        first_large[0] = 1;
        assert!(Component::Link(first_small) < Component::Link(first_large));
        assert!(a("1.~00000000000000000000000000000002") < a("1.~01000000000000000000000000000000"));
    }

    #[test]
    fn order_of_addresses_is_definition_d2() {
        // numbers compare as numbers; the texts compare the opposite way
        assert!(a("1.2") < a("1.10"));
        assert!("1.10" < "1.2");
        // a prefix is first
        assert!(a("1.1") < a("1.1.0"));
        // each object component is before each link component
        assert!(a(&format!("1.{BIG}")) < a(&format!("1.{L1}")));
        assert!(a(&format!("1.{L1}")) < a(&format!("1.{L2}")));
        let mut v = vec![a("2"), a("1.10"), a(&format!("1.{L1}")), a("1"), a("1.2"), a("1.2.0")];
        v.sort();
        let got: Vec<String> = v.iter().map(|x| x.to_string()).collect();
        assert_eq!(got, ["1", "1.2", "1.2.0", "1.10", &format!("1.{L1}"), "2"]);
    }

    /// Each address with 1 to 4 components from two numbers and two link values: 170 addresses.
    fn small_space() -> Vec<Address> {
        let mut lo = [0u8; 16];
        lo[15] = 2;
        let mut hi = [0u8; 16];
        hi[0] = 1;
        let parts = [Component::Object(0), Component::Object(7), Component::Link(lo), Component::Link(hi)];
        let mut all: Vec<Vec<Component>> = vec![vec![parts[0]], vec![parts[1]]];
        let mut level = all.clone();
        for _ in 1..4 {
            let mut next = Vec::new();
            for v in &level {
                for c in parts {
                    let mut w = v.clone();
                    w.push(c);
                    next.push(w);
                }
            }
            all.extend(next.iter().cloned());
            level = next;
        }
        all.into_iter().map(|v| Address::from_components(v).unwrap()).collect()
    }

    #[test]
    fn total_order_and_display_is_injective_and_round_trips_on_the_complete_small_space() {
        let all = small_space();
        assert_eq!(all.len(), 170);
        for x in &all {
            assert_eq!(&x.to_string().parse::<Address>().unwrap(), x);
            if let Some(p) = x.parent() {
                assert!(p.is_prefix_of(x) && p < *x);
            }
            for y in &all {
                assert_eq!(x.cmp(y) == Ordering::Equal, x == y);
                assert_eq!(x.cmp(y), y.cmp(x).reverse());
                assert_eq!(x.to_string() == y.to_string(), x == y);
                if x.is_prefix_of(y) && x != y {
                    assert!(x < y);
                }
                for z in &all {
                    if x <= y && y <= z {
                        assert!(x <= z);
                    }
                }
            }
        }
    }

    #[test]
    fn each_subtree_is_one_continuous_part_of_the_order() {
        // Complete small space, and the same space with each third address removed (parents absent).
        let full = small_space();
        let holes: Vec<Address> = full.iter().enumerate().filter(|(i, _)| i % 3 != 0).map(|(_, x)| x.clone()).collect();
        for set in [full.clone(), holes] {
            let mut s = set;
            s.sort();
            for p in &full {
                let idx: Vec<usize> = s.iter().enumerate().filter(|(_, x)| p.is_prefix_of(x)).map(|(i, _)| i).collect();
                if let (Some(first), Some(last)) = (idx.first(), idx.last()) {
                    assert_eq!(last - first + 1, idx.len(), "the subtree of {p} is not continuous");
                }
            }
        }
    }

    #[test]
    fn immediate_children_are_objects_then_links_in_the_small_space() {
        let mut s = small_space();
        s.sort();
        for p in s.iter().filter(|p| p.depth() < 4) {
            let kids: Vec<bool> = s.iter().filter(|x| x.parent().as_ref() == Some(p)).map(|x| x.is_link()).collect();
            assert_eq!(kids, [false, false, true, true], "children of {p}");
        }
        // in the full order the immediate children are not one continuous part
        assert!(a("1.2") < a("1.2.0") && a("1.2.0") < a("1.5"));
        assert!(a(&format!("1.2.{L1}")) < a("1.5"));
    }
}
