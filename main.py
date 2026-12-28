"""Entry point for the make.fun image bounty "Proud of the Lopsided Loaf".

Artwork: a tiny, earnest kitchen robot dusted in flour, grinning proudly as
it lifts a giant, hilariously lopsided twisted sourdough loaf overhead like
a trophy. Its belly is a glowing oven window, a whisk serves as its
antenna, and a flour bowl lies spilled on the table.

The gag: the loaf is so badly off-kilter it can only be called a twisted
lopsided trophy — and the little robot beams as if it won the gold medal.
The proud grin, the glowing oven belly, and the whisk antenna make the
charmer; the twisted loaf hoisted overhead is the punchline.

Behavior:
  1. Locate entry.png next to this script (independent of the current
     working directory).
  2. Validate it: exists, <= 1 MiB, valid PNG signature, first chunk is IHDR
     with length 13, and dimensions are exactly 1024x1024.
  3. Resolve the output directory from MAKEFUN_OUTPUT_DIR (default /output),
     creating it if needed.
  4. Copy entry.png byte-for-byte to <output>/entry.png (no re-encoding).
  5. Verify integrity by comparing SHA-256 digests of source and written
     file; exit with a clear message on any failure.

Deterministic: no network, no randomness, no clock reads. Standard library
only.
"""

import hashlib
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"  # 8-byte PNG file signature
# Guard: entry.png must be exactly 1024x1024 and at most 1 MiB. validate_png()
# fails loudly (clear message, exit 1) on any violation; this script never
# re-encodes or resizes, so a mismatch means the source artwork is wrong.
MAX_BYTES = 1048576  # 1 MiB hard cap on the artwork size
EXPECTED_DIMENSIONS = (1024, 1024)
DEFAULT_OUTPUT_DIR = "/output"


def fail(message: str) -> None:
    """Print a clear failure message and terminate the process."""
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def locate_artwork() -> str:
    """Return the path to entry.png beside this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def read_file(path: str) -> bytes:
    """Read a file into memory, failing clearly if it cannot be read."""
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail(f"could not read {path}: {exc}")


def sha256_hex(data: bytes) -> str:
    """Return the SHA-256 hex digest of the given bytes."""
    return hashlib.sha256(data).hexdigest()


def validate_png(source_path: str, data: bytes) -> None:
    """Validate that the data is the expected 1024x1024 PNG artwork.

    Checks, in order:
      - file size at most 1 MiB
      - PNG signature
      - first chunk is IHDR with chunk length exactly 13
      - IHDR width and height are exactly 1024 x 1024
    """
    if not os.path.isfile(source_path):
        fail(f"artwork not found: {source_path}")

    if len(data) > MAX_BYTES:
        fail(
            f"artwork is {len(data)} bytes, exceeding the {MAX_BYTES}-byte limit"
        )

    if len(data) < len(PNG_SIGNATURE) or not data.startswith(PNG_SIGNATURE):
        fail("artwork does not start with the PNG signature")

    # PNG chunk layout: 4-byte length, 4-byte type, payload, 4-byte CRC.
    if len(data) < 12 + 25:  # signature + first chunk header + IHDR payload
        fail("artwork is too short to contain an IHDR chunk")

    chunk_len = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR":
        fail(f"first PNG chunk is {chunk_type!r}, expected IHDR")
    if chunk_len != 13:
        fail(f"IHDR chunk length is {chunk_len}, expected 13")

    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_DIMENSIONS:
        fail(
            f"artwork is {width}x{height}, expected "
            f"{EXPECTED_DIMENSIONS[0]}x{EXPECTED_DIMENSIONS[1]}"
        )


def resolve_output_dir() -> str:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def ensure_output_dir(output_dir: str) -> None:
    """Create the output directory (and parents) if it does not exist."""
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        fail(f"could not create output directory {output_dir}: {exc}")


def copy_and_verify(source_path: str, source_data: bytes, output_dir: str) -> int:
    """Copy the artwork byte-for-byte, verify SHA-256, return bytes copied."""
    dest_path = os.path.join(output_dir, "entry.png")

    try:
        shutil.copyfile(source_path, dest_path)
    except OSError as exc:
        fail(f"could not copy {source_path} to {dest_path}: {exc}")

    written_data = read_file(dest_path)
    source_digest = sha256_hex(source_data)
    written_digest = sha256_hex(written_data)
    if source_digest != written_digest:
        fail(
            "integrity check failed: SHA-256 mismatch "
            f"(source {source_digest}, written {written_digest})"
        )
    return len(source_data)


def main() -> None:
    source_path = locate_artwork()
    data = read_file(source_path)
    validate_png(source_path, data)

    output_dir = resolve_output_dir()
    ensure_output_dir(output_dir)

    copied = copy_and_verify(source_path, data, output_dir)
    dest_path = os.path.join(output_dir, "entry.png")
    print(f"Copied {copied} bytes to {dest_path}")


if __name__ == "__main__":
    main()
