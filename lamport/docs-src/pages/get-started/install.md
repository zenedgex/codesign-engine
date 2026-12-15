# Install

Lamport is a Python package with a Rust core. It needs Python 3.10 or later. It is not on PyPI: each [GitHub release](https://github.com/inferphysics/lamport/releases/latest) has prebuilt wheels, and every other platform builds from source.

## From a release wheel

Wheels are built for Linux x86_64, Linux aarch64 and Windows x64. Each comes with a CycloneDX SBOM and a build-provenance attestation. Pick the wheel for your platform from the [latest release](https://github.com/inferphysics/lamport/releases/latest):

```sh
pip install https://github.com/inferphysics/lamport/releases/download/v0.4.0/lamport-0.4.0-cp310-abi3-manylinux_2_28_x86_64.whl
lamport --version
```

Verify a downloaded wheel's provenance with the GitHub CLI:

```sh
gh attestation verify lamport-0.4.0-cp310-abi3-manylinux_2_28_x86_64.whl --repo inferphysics/lamport
```

The examples use the model, machine and workload files in the repository, so clone it too:

```sh
git clone https://github.com/inferphysics/lamport && cd lamport
```

!!! note "macOS"
    No macOS wheel is attached yet: GitHub's macOS runners were unavailable when the release was built. Build from source on macOS.

## From source

To run `main`, or on a platform without a wheel, build from source. You need:
- Rust 1.89 or later;
- [uv](https://docs.astral.sh/uv/);
- CMake;
- LLVM/libclang, for the HiGHS solver bindings.

```sh
git clone https://github.com/inferphysics/lamport && cd lamport
uv sync
uv run maturin develop --uv --release
uv run lamport --version
```

On Windows, install LLVM with `winget install LLVM.LLVM`. If it isn't found automatically, set `LIBCLANG_PATH=C:\Program Files\LLVM\bin`. On Debian or Ubuntu, `apt-get install libclang-dev clang cmake` covers the native dependencies.

With a source build, prefix commands with `uv run`. With a wheel, run them directly.

## Next

[Quickstart: plan, run and check a model](quickstart.md).
