# Third-Party Asset Notices

The files under `docs/assets/tool-icons/` depict third-party products and are used only to identify the corresponding tools in this architecture reference. Product names, logos, trademarks, and registered trademarks remain the property of their respective owners; their appearance does not imply sponsorship or endorsement.

The icon set first entered this repository in commit `29c59465da0bcb14e9d2b7a21513f8fbedaeac24` on 2026-04-27 and moved into `docs/` in commit `4c4d32d7fb5174d8b491e489b0f9a562883cfc2f` on 2026-07-09. The original per-file download URLs and modification history were not recorded before import. The table therefore records the repository provenance, current checksum, and official project or owner reference without claiming that the current bytes came from those linked sites.

The repository's MIT license applies to the repository's original work and does not override third-party trademark, copyright, brand-guideline, or attribution requirements. Before reusing these images outside this identification context, verify the applicable terms with the owner or replace the image with an independently cleared asset.

| File | Identified product or owner | Official reference | SHA-256 |
|---|---|---|---|
| `audiobookshelf.svg` | Audiobookshelf | https://www.audiobookshelf.org/ | `560baf46422e3ff516d249b449bd331d6b257f1099a130150e10845a8c922a69` |
| `cloudflare-tunnel.svg` | Cloudflare Tunnel | https://www.cloudflare.com/products/tunnel/ | `305b57e3a44156ca7af4613cacbd86e3367ed9930b87a7b7d2eab0f619dee0e9` |
| `cloudflared.svg` | Cloudflare `cloudflared` | https://github.com/cloudflare/cloudflared | `eea28906f68f83104acd5303b92e405c32950b388604602b46a8c2fdba56ae5f` |
| `flaresolverr.svg` | FlareSolverr | https://github.com/FlareSolverr/FlareSolverr | `63eaecd7daa122f1cf43d6d169daf23d4356105b0e1bf1bab14a999f042aa2f5` |
| `jellyfin.svg` | Jellyfin | https://jellyfin.org/ | `7fc4518338c43e3304dbf741c9c35efef33f9dc06882495d8c0ea13b2d5276b9` |
| `npm.svg` | Nginx Proxy Manager | https://github.com/NginxProxyManager/nginx-proxy-manager | `261e9cf65e60fb5e802ebf0a4e7d65b42ad3bccf417428f921ee90ac659c0e84` |
| `prowlarr.svg` | Prowlarr | https://github.com/Prowlarr/Prowlarr | `a8ed9073263696dcaec3c6dc477c82dae4fc83dd13914899def26388758784f0` |
| `qbittorrent.png` | qBittorrent | https://www.qbittorrent.org/ | `0526d31b635e7b1f4748bb0e6a660b30b4d885a50e8c3f60ea9e5caf5b2c50b8` |
| `radarr.png` | Radarr | https://github.com/Radarr/Radarr | `5495a3685876055b7a96fd70acc947e2d10b1a2317c4c74cae935772e178d704` |
| `romm.svg` | RomM | https://github.com/rommapp/romm | `68443255875b12a6db3e0b42b82480ec5440797f2ebc3a5d3ae6e5da16a2a13f` |
| `seerr.svg` | Seerr | https://github.com/seerr-team/seerr | `b063bcbcb04f780466bbe8f01b0523e5fb3ff67dc32cb0347ad7612fbdfa09f4` |
| `shelfmark.png` | Shelfmark | https://github.com/calibrain/shelfmark | `51ae49bb77c8bbb1803acd3a70118464331d1d69230836d37abb1521c8575df5` |
| `sonarr.png` | Sonarr | https://github.com/Sonarr/Sonarr | `c07bb4d749676a80a5f26022e55097431193cb2a8622e00e151d5826026097cb` |
| `unraid.svg` | Unraid | https://unraid.net/ | `61411129e6c4e2ccf13002f93597bff2a4deb64b0605cd7313cc4274c9e3d5c3` |

When an icon changes, update its checksum and provenance entry in the same change.

## Inline interface icons

Commit `99998ec` replaced the Lucide 0.468.0 CDN script with 15 local glyph definitions in `docs/js/homelab.js`. Comparing SVG element names and attributes against that release confirmed all three lines of the menu glyph match. The info and shield-check glyphs each share one element with their namesakes. The other 12 had no identical elements under this comparison. Different path encodings can draw the same shape, and the commit does not document individual authorship.

The distributed JavaScript includes the Lucide copyright and permission notice and the Feather MIT notice for the upstream collection’s Feather portions. [Lucide 0.468.0 menu](https://github.com/lucide-icons/lucide/blob/0.468.0/icons/menu.svg) · [Lucide release license](https://github.com/lucide-icons/lucide/blob/0.468.0/LICENSE) · [Feather license](https://github.com/feathericons/feather/blob/v4.29.2/LICENSE)
