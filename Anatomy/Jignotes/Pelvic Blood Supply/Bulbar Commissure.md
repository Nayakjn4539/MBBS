---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 713
---
# Bulbar Commissure

### Bulbar Commissure and its Pelvic Blood Supply

*Please note that explicit details regarding the exact structure of the "Bulbar Commissure" are drawn from independent anatomical expertise to provide a complete answer, as it is not directly described in the provided text. The corresponding pelvic blood supply, however, is heavily supported by the provided literature. Independent verification of the commissure's exact morphology is recommended.*

#### Anatomical Overview
The **bulbar commissure** (commissura bulborum or pars intermedia) is a thin, narrow band of erectile tissue that connects the anterior ends of the two distinct halves of the bulb of vestibule in females. 
*   **Location:** It crosses the midline, passing anterior to the external urethral orifice and posterior to the clitoris.
*   **Male Homologue:** In males, the bulb of the penis is a single fused midline structure. Embryologically and conceptually, this midline fusion represents the union of the two bulbs, functioning similarly to the bulbar commissure in females.

> [!warning] Diagram Alert
> Anatomical position of the bulbar commissure relative to the bulbs of the vestibule, urethra, and its arterial supply via the internal pudendal artery branches

#### Pelvic Blood Supply to the Bulbar Region
The blood supply to the bulbar commissure and the associated bulbs is highly vascular, derived exclusively from the terminal branches of the pelvic arterial system.

**1. Primary Arterial Source**
The erectile tissues of the perineum receive their blood supply through the **[[internal pudendal artery]]**, which is the smaller terminal branch of the anterior trunk of the internal iliac artery.

**2. Arterial Course and Pathway**
*   **Origin:** Arises from the anterior division of the internal iliac artery in the lesser pelvis.
*   **Exit:** Leaves the pelvic cavity through the greater sciatic foramen (below the piriformis muscle).
*   **Re-entry:** Curves around the ischial spine and sacrospinous ligament to enter the perineum via the lesser sciatic foramen.
*   **Transit:** Travels along the lateral wall of the ischioanal fossa within the **[[pudendal canal]]** (Alcock's canal), accompanied by the pudendal nerve.
*   **Termination:** Enters the urogenital triangle (deep perineal pouch) above the perineal membrane and branches to supply the erectile tissues of the superficial perineal space.

**3. Specific Branches to the Bulbar Commissure**
The internal pudendal artery gives off specific stems of origin to supply the external genitalia. The *artery of the bulb of the vestibule* (in females) or the *artery of the bulb of the penis* (in males) pierces the perineal membrane to directly engorge the bulb and its commissure.

| Arterial Branch | Target Erectile Tissue / Structure |
| :--- | :--- |
| **Artery of the bulb** | Bulb of the vestibule (and bulbar commissure) / Bulb of penis |
| **Urethral artery** | Anterior part of the urethra / corpus spongiosum |
| **Deep artery** | Crus and corpus cavernosum of the clitoris/penis |
| **Dorsal artery** | Skin, fascia, and glans of the clitoris/penis |

#### Venous Drainage
*   The venous blood from the bulbar commissure and bulbs drains into the **internal pudendal veins**.
*   These tributaries follow the exact reverse course of the arterial branches, traveling back through the pudendal canal, ultimately draining into the **internal iliac vein** and returning to the systemic caval circulation.

#### Applied Clinical Anatomy
*   **Childbirth Trauma:** Disruption of the vascular supply to the bulbar region (e.g., during an episiotomy or a severe perineal tear) can cause significant blood collection (hematoma) in the superficial perineal space due to the high vascularity of the erectile tissues.
*   **Vascular Disease:** Reduced blood flow through the internal pudendal artery—often a result of vascular disease (atherosclerosis) in the abdominal aorta or internal iliac artery—can lead to compromised engorgement of the bulbar tissues and erectile dysfunction.

#### Mnemonic
To remember the terminal branches of the Internal Pudendal Artery supplying the perineum and erectile tissues: **"I Prefer A Unicorn's Deep Dorsum"**
*   **I**nferior rectal artery
*   **P**erineal artery
*   **A**rtery of the bulb
*   **U**rethral artery
*   **D**eep artery
*   **D**orsal artery

---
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
