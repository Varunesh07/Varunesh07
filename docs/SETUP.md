# Setup

Review README.md and the previews before copying the publishable files into the profile repository.

1. In GitHub Settings → Developer settings → Personal access tokens → Tokens (classic), create an expiring token with the minimum public-profile access needed. The optional `read:user` scope can include private/internal contributions when authorized.
2. In the profile repository, open Settings → Secrets and variables → Actions → New repository secret. Name it `POWER_CORE_TOKEN` and paste the token value.
3. Enable Actions and ensure the repository permits the workflow's `contents: write` permission.
4. Run **Update Power Core** from the Actions tab. The schedule is 02:23 UTC daily.

The read token authorizes GitHub GraphQL. The built-in Actions token commits the image. Calendar activity is subject to GitHub counting rules. Private/restricted contributions depend on the viewer's permissions and profile settings. Publishing aggregate private activity can reveal activity patterns. Choose permissions and profile settings accordingly.

The current image is marked PENDING because no calendar token is available locally. Authenticated generation reads the rolling 364-day UTC period ending today. A failed retrieval preserves the previous successful image.

Reference: [GitHub GraphQL contribution calendar](https://docs.github.com/en/graphql/reference/users).

## Local maintenance

Python 3.12+ is sufficient for generation, artwork and validation. Pillow is needed for inspecting and copying the supplied GIF files.

```powershell
python scripts/build_artwork.py
python scripts/validate_assets.py
python scripts/render_preview.py
```

Set POWER_CORE_TOKEN using a secure environment mechanism and run `python scripts/generate_power_core.py` for a live update. Use `--output` to test a separate path. `--pending` creates an initial pending design only when the target does not exist.

After approval, copy README.md, assets/, scripts/, .github/workflows/ and the relevant documentation into Varunesh07/Varunesh07. Keep the original workspace GIFs and browser caches outside the publishing selection.
