---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 740
---

# Greater Vestibular Gland

### Morphology and Location
The **greater vestibular glands**, also known as Bartholin's glands, are paired female accessory sex glands. 
*   **Shape and Appearance:** They are two small, round or oval, reddish-yellow bodies.
*   **Anatomical Position:** They are situated in the superficial perineal space of the female urogenital region.
*   **Relations:** They flank the vaginal orifice and lie in contact with the posterior ends of the bulbs of the vestibule, which often partially overlap them. 

### The Duct System
The secretions of the gland are transported via a dedicated duct system into the vestibule of the vagina.
*   **Length:** Each duct is approximately 2 cm long.
*   **Opening Location:** The ducts open into the vestibule in the groove situated between the hymen and the labium minus (inner side of the labia minora).
*   **Clock-face Anatomy:** Clinically, these openings are located at approximately the **5 and 7 o'clock positions** relative to the vaginal orifice.

### Microscopic Anatomy (Histology)
The glands and their ducts exhibit distinct histological features suited for their secretory role:
*   **Secretory Units:** The gland is composed of tubulo-acinar (or tubuloalveolar) tissue.
*   **Glandular Epithelium:** The secretory acini are lined by tall columnar cells that feature basally pushed nuclei due to the accumulation of mucin in their apical cytoplasm.
*   **Ductal Epithelium:** The lining of the excretory duct undergoes a transition as it approaches the surface:
    *   *Near the acini (proximal):* Cuboidal epithelium.
    *   *Mid-portion:* Transitional epithelium.
    *   *Near the mouth (distal):* Stratified squamous epithelium.

### Function
*   The primary function of the greater vestibular glands is to secrete a clear or whitish mucus.
*   This secretion is released during sexual arousal to provide essential lubrication for the vaginal vestibule and introitus.

### Homology and Embryology
*   **Homology:** The greater vestibular glands in females are the anatomical homologues of the bulbourethral gland (Cowper's gland) in males. 
*   **Embryological Origin:** Both the greater vestibular glands and their male counterparts develop from the endoderm of the urogenital sinus.

> [!warning] Diagram Alert
> coronal section of female perineum showing the location of the greater vestibular glands in the superficial perineal space and their ducts opening into the vestibule

### Summary Table: Key Features of the Greater Vestibular Gland

| Feature | Description |
| :--- | :--- |
| **Eponym** | Bartholin's Gland |
| **Space/Compartment** | Superficial perineal space |
| **Gland Type** | Tubulo-acinar (mucus-secreting) |
| **Duct Length** | ~ 2 cm |
| **Duct Opening** | Groove between hymen and labium minus (5 and 7 o'clock) |
| **Male Homologue** | Bulbourethral (Cowper's) gland |
| **Embryonic Source** | Urogenital sinus |

> **Mnemonic to remember the duct openings and function:**
> **"5 to 7 PM"**
> The ducts open at the **5** and **7** o'clock **P**ositions and **P**roduce **M**ucus.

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
