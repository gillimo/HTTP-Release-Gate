# Contributor appreciation certificate

This is project-issued recognition of a first merged contribution, not an accredited professional certification or a GitHub-issued award. The public pull request is the contribution record. Only a username, merge date and pull request number are used.

The workflow checks the full history of merged PRs targeting upstream main by GitHub user ID, so repeat contributors receive the ordinary thank-you message instead. The first-contribution PDF is an Actions artifact (requested retention: 90 days); its link requires GitHub sign-in. The PDF itself may be saved locally and includes a clickable link to the merged PR. No email addresses or repository collaborator permissions are needed.

## Rendering and maintenance

`render.py` uses only the Python standard library and the checked-in, compressed base64-encoded PDF template. The template embeds subset fonts and preallocated fixed-length ASCII text slots. Rendering keeps the PDF cross-reference offsets and stream lengths fixed; tests cover invalid input, long names and the verification link.

Example (synthetic data, for local testing only):

```sh
python3 .github/certificates/render.py --username sample-contributor --pr 123 --merged-date 2026-12-29 --output /tmp/certificate.pdf
```

The optional `build_template.py` is the design source; it uses ReportLab and the six named font files from Playfair Display and Open Sans (both open fonts distributed under the SIL Open Font License). The font subsets are embedded in the PDF, not separately distributed as font files. See [Playfair Display](https://github.com/clauseggers/Playfair-Display) and [Open Sans](https://github.com/googlefonts/opensans).

For a design-only change, run the builder with `--font-dir` containing the six named TTFs and `--output template.pdf`, then encode it using `base64.encodebytes(zlib.compress(..., 9))`. If changing fonts or font versions, regenerate the width tables in `render.py` from the matching ReportLab font metrics too. Test both short and 39-character usernames and inspect the resulting printed page before updating the template. ReportLab is not installed in the running workflow or included in the HTTP Release Gate runtime package.
