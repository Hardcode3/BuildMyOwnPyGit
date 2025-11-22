import hashlib
import zlib
from pathlib import Path

from helpers import write_bfile

def hash_object(data: bytes, obj_type: str, write: bool = True):
    """Copmputes the hash of object's data for a given type.
    Writes the object to git database whenever specified.
    Returns SHA-1 object hash as an hexadecimal string.

    Note that an object is stored under '.git/objects/<sha_first>/<sha-last>'
    where '<sha-first>' are the two first chars of the 40 chars long sha1 hash
    and '<sha-last>' are the rest of the 40 chars long sha1 hash.

    Each object has a small header consisting of:

    - the object type
    - the length of the stored data
    - null byte

    Followed by the raw binary data.

    Args:
        data (bytes): bytes to write to the database
        obj_type (str): git object type
        write (bool, optional): Whether to write the object to git's database. Defaults to True.
    """
    header: bytes = f"{obj_type} {len(data)}".encode()
    full_data: bytes = header + b"\x00" + data
    sha1: str = hashlib.sha1(full_data).hexdigest()

    if write:
        obj_fname: Path = Path(".git") / "objects" / sha1[:2] / sha1[2:]
        if not obj_fname.exists(obj_fname):
            obj_fname.parent.mkdir(exist_ok=True)
            write_bfile(obj_fname, zlib.compress(full_data))
    return sha1
