use common_error::DaftResult;
use std::hash::BuildHasher;
use std::collections::VecDeque;

// Stub type for stable build
pub type SimdU64 = u64;

pub fn load_simd(v: impl IntoIterator<Item = u64>, _num_hashes: usize) -> Vec<SimdU64> {
    v.into_iter().collect()
}

pub fn minhash(
    _s: &str,
    _perm_simd: (&[SimdU64], &[SimdU64]),
    _num_hashes: usize,
    _word_ngram_size: usize,
    _hasher: &impl BuildHasher,
) -> DaftResult<Vec<u32>> {
    Err(common_error::DaftError::InternalError("MinHash not available in stable build".into()))
}

pub fn minhash_in(
    _s: &str,
    _perm_simd: (&[SimdU64], &[SimdU64]),
    _num_hashes: usize,
    _word_ngram_size: usize,
    _hasher: &impl BuildHasher,
    _alloc: &mut VecDeque<isize>,
) -> DaftResult<Vec<u32>> {
    Err(common_error::DaftError::InternalError("MinHash not available in stable build".into()))
}
