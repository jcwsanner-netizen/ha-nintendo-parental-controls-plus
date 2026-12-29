# Upstream tracking

Base: https://github.com/theSiegs/ha-nintendo-parental (branch `ha/core-dev-next-playing`). The integration source is copied into `custom_components/nintendo_parental_controls`. Our local patch in `services.py` changes only `add_bonus_time` and `cancel_bonus_time` to regular service registration, allowing standard HA users to invoke them; other settings-changing services remain admin-only.

Use the GitHub Actions workflow `Sync upstream` to refresh source and reapply this patch. Review and test the diff before deployment.

Original Home Assistant/theSiegs notices and Apache-2.0 licensing are retained.
