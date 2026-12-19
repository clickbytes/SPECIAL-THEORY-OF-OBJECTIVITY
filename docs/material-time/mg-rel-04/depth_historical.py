"""Resume the frozen MG4 full-depth remainder with its own transfer record."""
import depth_prefix


def main():
    # Full-scope transfer must use the native first local cell. Preserve the
    # already archived joint-focus validation and its immutable result.
    depth_prefix.VALIDATION = depth_prefix.s.HERE / "depth-prefix-validation-full.json"
    depth_prefix.main()


if __name__ == "__main__":
    main()
