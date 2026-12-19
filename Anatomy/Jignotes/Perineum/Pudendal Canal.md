---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 750
---

# Pudendal Canal

### Pudendal Canal (Alcock's Canal)

The pudendal canal, also known as Alcock's canal, is a fascial tunnel located in the perineum that serves as the primary conduit for the neurovascular bundle supplying the external genitalia and perineal region. 

#### Location and Extent
*   **Location**: It is situated in the lateral wall of the ischioanal fossa, lying just above the sacrotuberous ligament. It is positioned approximately 4 cm superior to the inferior margin of the ischial tuberosity.
*   **Extent**: The canal extends from the lesser sciatic notch to the posterior border of the perineal membrane.
*   **Formation**: The canal is formed by the connective tissue and fascia covering the medial surface of the [[obturator internus]] muscle. It is specifically created either by the splitting of the obturator fascia or as a distinct space between the obturator fascia and the lunate fascia.

#### Contents of the Canal
The canal acts as a protective fascial sheath for the main neurovascular structures of the perineum. 

| Structure | Description |
| :--- | :--- |
| **[[Pudendal nerve]]** | The chief somatic nerve of the perineum, originating from the sacral plexus (S2, S3, S4). |
| **Internal pudendal artery** | A terminal branch of the anterior division of the internal iliac artery, supplying the perineum and external genitalia. |
| **Internal pudendal veins** | Venae comitantes that run alongside the internal pudendal artery and ultimately drain into the internal iliac vein. |

#### Course and Branches within the Canal
As the neurovascular bundle travels from the posterior end of the canal to the anterior end, it gives off crucial branches to the surrounding musculature and skin.

*   **Pudendal Nerve**: 
    *   Enters the canal after crossing the apex of the sacrospinous ligament and passing through the lesser sciatic foramen.
    *   *Posterior part of the canal*: Gives off the **inferior rectal (anal) nerve**, which pierces the medial wall of the canal to cross the ischioanal fossa and supply the external anal sphincter, anal canal lining below the pectinate line, and perianal skin.
    *   *Terminal branches*: It then divides into the larger **perineal nerve** (supplying perineal muscles and scrotal/labial skin) and the smaller **dorsal nerve of the penis/clitoris**.
*   **Internal Pudendal Artery**: 
    *   *Posterior part of the canal*: Gives off the **inferior rectal (anorectal) artery**, which accompanies the inferior rectal nerve.
    *   *Anterior part of the canal*: Gives off the **perineal artery** before continuing into the deep perineal space as the artery of the penis or clitoris.
*   **Internal Pudendal Vein**: Receives the inferior anorectal veins near the posterior end of the pudendal canal.

> [!warning] Diagram Alert
> Coronal section of the pelvis showing the ischioanal fossa, the obturator internus muscle covered by obturator fascia, and the pudendal canal on the lateral wall enclosing the pudendal nerve and internal pudendal vessels

#### Clinical Anatomy
*   **Pudendal Nerve Block**: The pudendal nerve occupies a constant, predictable position as it crosses over the ischial spine before entering the pudendal canal. A local anesthetic can be injected near the ischial spine—often guided by a finger placed through the lateral wall of the vagina or the rectum—to block the nerve. This procedure provides effective regional anesthesia for the perineal and anal skin, making it highly useful for painless vaginal deliveries, forceps deliveries, and episiotomies.
*   **Ischioanal Abscess Surgery**: During surgical drainage or perineal excisions involving the ischioanal fossa, the inferior anorectal vessels (which branch off within the pudendal canal) must be carefully identified and ligated. If severed near the canal, they can retract laterally into the pudendal canal and cause troublesome, concealed bleeding.

> **Mnemonic:** Branches of the Pudendal Nerve inside the canal: 
> **I** **P**ass **D**own
> **I**nferior rectal nerve
> **P**erineal nerve
> **D**orsal nerve of the penis/clitoris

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
