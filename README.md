# Nintendo Switch Parental Controls Plus

A HACS custom integration based on Home Assistant Core's Nintendo Switch Parental Controls and [theSiegs/ha-nintendo-parental](https://github.com/theSiegs/ha-nintendo-parental).

## What this fork changes

- Retains upstream fixes and features.
- Makes **Add bonus time** (`nintendo_parental_controls.add_bonus_time`) and **Cancel bonus time** (`nintendo_parental_controls.cancel_bonus_time`) callable by standard, non-admin Home Assistant users.
- Keeps other settings-changing actions administrator-only.
- Uses the same integration domain and config-entry identity, so it can override the built-in integration without reconfiguring Nintendo sign-in.

## Install with HACS

1. HACS → ⋮ → Custom repositories.
2. Add `https://github.com/jcwsanner-netizen/ha-nintendo-parental-controls-plus`, category **Integration**.
3. Download **Nintendo Switch Parental Controls Plus**.
4. Restart Home Assistant.
5. Check Settings → Devices & services → Nintendo Switch parental controls and verify your existing config entry loaded.
6. Test Add bonus time and Cancel bonus time as a non-admin user.

This overrides the built-in `nintendo_parental_controls` domain. Do not install it alongside another custom copy of the same domain. Back up HA before installation.

## Service examples

```yaml
action: nintendo_parental_controls.add_bonus_time
data:
  device_id: YOUR_NINTENDO_DEVICE_ID
  bonus_time: 15
```

```yaml
action: nintendo_parental_controls.cancel_bonus_time
data:
  device_id: YOUR_NINTENDO_DEVICE_ID
```

Current upstream schema supports 5–60 minutes or -1 for unlimited (if allowed by Nintendo). The console applies changes when it next syncs.

## Updates

HACS installs updates from this repository. GitHub Actions → **Sync upstream** → **Run workflow** refreshes the copied integration and reapplies the two permission changes. Review the diff and test before installing.

## Security note

Granting standard users these actions lets them extend or revoke today's play time. It does not bypass Nintendo authentication or Home Assistant login. Keep all other configuration-changing services admin-only.

Apache-2.0; original attribution retained in LICENSE and NOTICE. Not affiliated with or endorsed by Nintendo.
