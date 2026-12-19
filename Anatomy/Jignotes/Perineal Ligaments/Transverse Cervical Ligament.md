---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 756
---

# Transverse Cervical Ligament

The **Transverse Cervical Ligament** is one of the most critical primary (true) ligaments providing support to the female pelvic viscera. It forms a vital part of the pelvic connective tissue architecture.

#### Synonyms
Because of its extensive clinical and anatomical significance, this ligament is known by several alternative names in medical literature:
*   **Cardinal ligament**
*   **Ligament of Mackenrodt**
*   **Lateral cervical ligament**
*   **Paracervical ligament**
*   **Retinacula uterine sustentaculum of Bonny**

#### Morphology and Location
*   **Nature:** It is a strong, fan-shaped condensation of the visceral or endopelvic fascia. 
*   **Arrangement:** The ligaments radiate laterally outward from the cervix, functioning much like the "spokes of a wheel" around the central hub of the cervical tissue.
*   **Position:** It is situated transversely at the base of the broad ligament, located immediately superior to the [[levator ani]] muscle of the pelvic floor.

#### Attachments
*   **Medial Attachment:** The medial fibers are firmly attached to the lateral aspects of the supravaginal part of the cervix and the lateral parts of the upper vaginal wall (vaginal fornix).
*   **Lateral Attachment:** The fibers fan out to attach extensively to the lateral pelvic wall.

> [!warning] Diagram Alert
> coronal section of the female pelvis showing the fan shaped transverse cervical ligaments connecting the cervix to the lateral pelvic wall with the ureter passing under the uterine vessels

#### Anatomical Relations and Traversing Structures
The transverse cervical ligament is highly vascular and closely related to major structures crossing the pelvic brim:
1.  **Vascular Structures:** The uterine vessels (uterine artery and vein) run transversely within the upper fibrous condensation of this ligament to reach the uterus.
2.  **Urological Structures:** The lower parts of the [[ureters]] traverse through the cardinal ligaments as they course anteromedially to enter the urinary bladder. 

*Note: The relationship where the ureter passes directly inferior to the uterine artery within this ligament is a critical surgical landmark.*

#### Functions
| Function | Description |
| :--- | :--- |
| **Primary Support** | Acts as the main "true support" of the [[uterus]], holding the cervix securely in its anatomical position in the pelvic cavity. |
| **Prevention of Prolapse** | Prevents the downward sagging (prolapse) of the uterus through the vaginal canal. |
| **Vascular Conduit** | Serves as a protective neurovascular conduit for the parametrial and paracolpial tissues supplying the cervix and vagina. |

#### Clinical Anatomy
*   **Uterine Prolapse:** Weakness, stretching, or tearing of the transverse cervical ligaments (often occurring during difficult or multiple childbirths) compromises the primary support of the uterus, leading to uterine prolapse into the vaginal canal.
*   **Hysterectomy Precaution:** During surgical removal of the uterus (hysterectomy), the transverse cervical ligaments must be clamped and divided. The surgeon must exercise extreme caution to avoid ligating or transecting the ureters, which lie closely packed under the uterine artery within this ligament.

> **Mnemonic for Traversing Structures:**
> **"Water under the Bridge"** 
> *Water* (Ureter) flows *under* the *Bridge* (Uterine Artery) precisely inside the Transverse Cervical (Cardinal) Ligament.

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
