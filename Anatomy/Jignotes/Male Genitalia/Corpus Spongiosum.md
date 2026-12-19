---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 720
---

# Corpus Spongiosum

The corpus spongiosum is a single, median, ventral mass of erectile tissue located within the body of the penis. It is one of the three erectile columns of the male genitalia, distinctly specialized to house and protect the urethra during erection and ejaculation. 

#### Gross Anatomy and Extent
*   **Proximal Part (Root):** It begins in the superficial perineal pouch as the **bulb of the penis**. The bulb is firmly attached to the inferior surface of the perineal membrane and is covered by the bulbospongiosus muscle. 
*   **Body (Shaft):** As it continues forward from the bulb, it forms the cylindrical corpus spongiosum, which lies in the ventral groove between the paired corpora cavernosa. 
*   **Distal Part:** The terminal portion expands into a conical enlargement known as the glans penis, which caps the blunt ends of the corpora cavernosa. The rounded base of the glans is called the corona.
*   **Contents:** Throughout its entire length, the corpus spongiosum is traversed by the spongy urethra, terminating at the external urethral orifice at the tip of the glans.

#### Histology and Microscopic Structure
*   **Erectile Tissue:** It is composed of a sponge-like network of endothelium-lined vascular spaces (caverns) separated by trabeculae of smooth muscle and connective tissue. 
*   **Vascular Spaces:** The cavernous spaces within the corpus spongiosum are noticeably smaller and finer than those in the corpora cavernosa. 
*   **Fibrous Covering:** It is surrounded by a relatively thin fibrous envelope called the [[tunica albuginea]]. This layer contains deep circular and superficial longitudinal fibers but is notably thinner and more elastic than the robust sheath surrounding the corpora cavernosa.
*   **Deep Fascia:** Along with the corpora cavernosa, it is enveloped by the deep fascia of the penis (Buck's fascia), which splits to encase the corpus spongiosum separately.

#### Blood Supply and Venous Drainage
*   **Arterial Supply:** 
    *   *Artery of the bulb of the penis:* Supplies the proximal bulbous portion.
    *   *Urethral artery:* Pierces the corpus spongiosum to supply it and the contained spongy urethra. 
    *   *Dorsal artery of the penis:* Provides collateral and retrograde branches to the glans penis and distal segments.
*   **Venous Drainage:** 
    *   Blood from the glans and distal corpus spongiosum drains predominantly into the **deep dorsal vein of the penis**, which empties into the prostatic venous plexus.
    *   Proximal portions drain into the internal pudendal veins via the veins of the bulb.

#### Functional Significance
Unlike the corpora cavernosa, the corpus spongiosum does not become fully engorged and rigid during a penile erection. The relative lack of massive erectile expansion and the highly elastic, thinner tunica albuginea ensure that the spongy urethra is not compressed. This maintains a patent urethral lumen, allowing for the unobstructed passage and forceful ejaculation of semen. 

#### Comparison of Penile Erectile Tissues

| Feature | Corpus Spongiosum | Corpora Cavernosa |
| :--- | :--- | :--- |
| **Number** | Single (Median, Ventral) | Paired (Dorsolateral) |
| **Proximal Origin** | Bulb of the penis | Crura of the penis |
| **Distal Termination** | Expands to form the glans penis | Blunt conical extremities covered by the glans |
| **Traversing Structure** | Spongy urethra | Deep artery of the penis |
| **Tunica Albuginea** | Thin, highly elastic | Thick, dense, and strong |
| **Cavernous Spaces** | Finer and smaller | Larger and more expansive |
| **Erectile Rigidity** | Remains relatively pliable during erection | Becomes highly rigid during erection |

#### Clinical Anatomy
*   **Rupture of the Spongy Urethra:** In severe perineal trauma (e.g., straddle injuries), the bulb of the penis and its enclosed spongy urethra can be crushed against the pubic arch. A rupture here causes urine to extravasate into the superficial perineal pouch. From there, it tracks into the scrotum, around the penis, and upward into the lower anterior abdominal wall deep to the membranous layer of superficial fascia (Scarpa's fascia). 
*   **Urethral Stricture Repair:** Because the corpus spongiosum has an exceptionally rich dual blood supply, surgeons can safely mobilize and divide it during reconstructive surgeries for urethral strictures without causing ischemic necrosis.

> [!warning] Diagram Alert
> Transverse section of the penis showing the ventral corpus spongiosum traversed by the urethra, the paired dorsal corpora cavernosa, the tunica albuginea, and Buck's fascia

**Mnemonic for the contents of the Superficial Perineal Pouch in males (where the root of the corpus spongiosum lies):**
**B**oys **C**an **S**ometimes **P**ee **E**verywhere
*   **B**ulb of the penis (with corpus spongiosum)
*   **C**rura of the penis (corpora cavernosa)
*   **S**uperficial transverse perineal muscle
*   **P**udendal nerve branches (scrotal)
*   **E**xternal genitalia muscles (Ischiocavernosus, Bulbospongiosus)

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
