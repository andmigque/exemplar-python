"""Print the disk usage of the filesystem that holds the current directory."""

import sys
from dataclasses import dataclass
from shutil import disk_usage


@dataclass(frozen=True)
class DiskUsageRecord:
    """Disk usage in bytes, as shutil.disk_usage reports it.

    >>> DiskUsageRecord(total=200, used=150, free=50)
    DiskUsageRecord(total=200, used=150, free=50)
    """

    total: int
    used: int
    free: int


class DiskUsageError(Exception):
    """Raised when the disk usage of the current directory cannot be read."""


class DiskUsage:
    """Read the disk usage of the filesystem that holds the current directory."""

    @staticmethod
    def get_bytes() -> DiskUsageRecord:
        """Return the total, used, and free bytes of the filesystem that holds ".".

        Raises:
            DiskUsageError: If the current directory cannot be read. The
                original OSError is chained as the cause.
        """
        try:
            usage = disk_usage(".")
        except OSError as error:
            # "from error" chains the original exception as __cause__, so the
            # traceback shows the OS error first, then this message.
            raise DiskUsageError(f"Cannot read disk usage: {error}") from error
        return DiskUsageRecord(usage.total, usage.used, usage.free)


def main() -> int:
    """Print the disk usage record and return the exit status.

    Returns 0 after printing the record, or 1 after writing the
    reason to standard error when the directory cannot be read.
    """
    try:
        record = DiskUsage.get_bytes()
    except DiskUsageError as error:
        print(error, file=sys.stderr)
        return 1
    print(record)
    return 0


if __name__ == "__main__":
    sys.exit(main())
