# Reproduce

- Run `python3 -IB audit/check.py` and compare the output with `audit/finite.txt`.
- Run `lean -DwarningAsError=true formal/Diagonal.lean` and compare `audit/lean-axioms.txt`.
- Build the cited TeX with the instructions in [paper/BUILD.md](paper/BUILD.md).
- Open `illustration/guide.html` for the offline rotatable 3D guide. Its GIF is generated from `illustration/diagram.py` by `illustration/make_guide.py` with Pillow.
- Verify the package with `shasum -a 256 -c SHA256SUMS.txt`.
