"""Legacy script entrypoint.

Use `python -m ce_img_ll` or the `ce-img-ll` command instead.
"""

from ce_img_ll.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
