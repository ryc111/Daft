use common_error::DaftResult;

use super::Series;
use crate::utils::supertype::try_get_supertype;

pub mod abs;
pub mod agg;
pub mod arithmetic;
pub mod between;
pub mod binary;
pub mod broadcast;
pub mod cast;
pub mod comparison;
pub mod concat;
pub mod downcast;
pub mod filter;
pub mod floor;
pub mod groups;
pub mod hash;
pub mod if_else;
pub mod is_in;
pub mod len;
pub mod log;
pub mod logical;
pub mod map;
pub mod minhash;
pub mod not;
pub mod null;
pub mod partitioning;
pub mod pow;
pub mod repeat;
pub mod search_sorted;
pub mod shift;
pub mod sketch_percentile;
pub mod sort;
pub mod struct_;
pub mod take;
pub mod time;
pub mod utf8;
pub mod zip;

pub fn cast_series_to_supertype(series: &[&Series]) -> DaftResult<Vec<Series>> {
    let mut iter = series.iter().map(|s| s.data_type().clone());
    let first = iter.next().unwrap();
    let supertype = iter.try_fold(first, |l, r| try_get_supertype(&l, &r))?;

    series.iter().map(|s| s.cast(&supertype)).collect()
}
