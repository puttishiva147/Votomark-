# Votomark Language v1.0.0 — Enterprise Protected Edition

<p align="center">
  <a href="https://shiva-technologies-group.vercel.app/"><img src="https://img.shields.io/badge/Explore%20STG-Official%20Website-C9A96E?style=for-the-badge&labelColor=111111" alt="Explore Shiva Technologies Group" /></a>
</p>

This distribution separates the public access protocol from the encrypted Votomark source.

## Votomark License & Access

Votomark can be used by normal users with compatible AI systems.

The Votomark package contains protected `.vkmx` files. These files are not intended to be directly readable or modified by end users.

## 🔐 Licensed Access Required

To unlock and use the protected Votomark components, users must purchase a valid Votomark license/access key.

Do not publish or share the decryption password publicly.

Licensed users receive their access credentials after purchase.

Unauthorized sharing, redistribution, or modification of protected Votomark components is not permitted.

## How It Works

**Purchase License → Receive Access → Load Votomark Package → AI reads the protected components → Use Votomark**

## Unlock

```bash
python3 tools/unlock.py
```

The unlocker securely prompts for the Master Password. It never stores the password.

## Security Model

- Each source file is encrypted independently with AES-256-GCM.
- A unique random salt and nonce are used per file.
- Password-derived keys use PBKDF2-HMAC-SHA256 with 600,000 iterations.
- File integrity is verified after decryption.
- The master password is not included in the encrypted manifest.

## Distribution Rule

Do not distribute the master password with the package.

Give access credentials separately to an authorized customer after purchase.

## Important

- Protected `.vkmx` files should not be manually modified.
- Do not share private access credentials.
- Do not redistribute the protected Votomark package without authorization.
- A valid license/access is required for authorized use of protected Votomark components.

**Votomark — Protected. Licensed. Ready for AI.**

---

## Ownership and credits

- **Project owner / creator:** Shiva Putti
- **GitHub:** [@puttishiva147](https://github.com/puttishiva147)
- **Repository:** [puttishiva147/Votomark-](https://github.com/puttishiva147/Votomark-)
- **Documentation reviewed:** 15 November 2026

Repository creation time and latest source update are maintained by GitHub repository metadata and commit history. The documentation review date above is not a substitute for either timestamp. Third-party libraries, APIs, trademarks and platform components retain their respective owners' rights and licence terms.

## Creator and official project links

Created by **Putti Shiva Mallaya** (also known as **Shiva Putti** and **Shiva Mallaya**).

- Official portfolio: https://shiva-personal-portfolio.vercel.app/
- Complete project directory: https://the-index-public.vercel.app/
- App catalogue: https://appkart-bay.vercel.app/

These names refer to the same creator. This repository documents this project; the official project directory links to other independent projects and their respective sources.

## Creator & Founder

**Putti Shiva Mallaya — Founder of EZflexz.**

EZflexz is the founder's public-facing technology and creative brand. EZflexz Studios represents its creative and production work. SHIVA TECHNOLOGIES GROUP (STG) is the broader corporate identity and organizational umbrella. This project remains documented according to its own product identity and scope.

---

<div align="center">
  <img src="assets/stg-wordmark.svg" alt="Shiva Technologies Group (STG) official wordmark" width="240" />
  <p><strong>Developed &amp; Maintained by Shiva Technologies Group (STG)</strong></p>
  <p>This project is part of the STG product portfolio. Its product identity, technical scope, licence, and third-party attributions remain as documented above.</p>
</div>


## Repository standards
[Contributing guidelines](CONTRIBUTING.md) · [Security policy](SECURITY.md)
