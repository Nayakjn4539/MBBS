---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 730
---
# Bulbourethral Glands

### Gross Anatomy and Location
The **Bulbourethral glands**, also historically known as **Cowper's glands**, are paired, pea-sized, round, and yellow lobulated structures belonging to the male accessory sex glands. 
*   **Dimensions:** They measure approximately 1 cm in diameter.
*   **Location:** They are situated within the [[Deep perineal pouch]] (urogenital diaphragm), resting superior to the perineal membrane and lateral to the membranous urethra. 
*   **Muscular Relations:** The glands are intimately surrounded by skeletal muscle fibers. Histologically, these are recognized as elements of the deep transverse perineal muscles that seamlessly blend with the 'tail' of the external urethral sphincter.

### The Excretory Ducts
Despite the glands themselves being located in the deep perineal space, their secretions are delivered distally into the next segment of the urethra.
*   **Length & Course:** Each excretory duct is notably long, measuring almost 3 cm.
*   **Pathway:** The ducts pass obliquely and anteriorly from the region of the membranous urethra, pierce the perineal membrane, and enter the superficial perineal space.
*   **Termination:** They open onto the floor of the bulbar portion of the Spongy urethra, approximately 2.5 cm below the perineal membrane.

> [!warning] Diagram Alert
> anatomical location and duct pathway of the bulbourethral glands relative to the membranous and spongy urethra

### Microscopic Anatomy (Histology)
Under the microscope, the bulbourethral glands present the following key features:
*   **Capsule & Architecture:** Each gland is enclosed by a thin, fibrous connective tissue capsule and is subdivided into several lobules.
*   **Secretory Units:** They are classic examples of compound Tubuloalveolar glands.
*   **Epithelial Lining:** The secretory acini are lined by a **simple columnar epithelium**.
*   **Immune Component:** Diffuse mucosa-associated lymphoid tissue (MALT) is characteristically interspersed within the glandular stroma.

### Secretions and Physiological Function
The secretions of the bulbourethral glands form the preseminal fluid (pre-ejaculate) and play a vital preparatory role in sexual reproduction:
*   **Volume Contribution:** They contribute between 5% to 10% of the total ejaculate volume.
*   **Composition:** The glands secrete clear, mucus-like fluid containing both acidic and neutral mucins. Biochemical constituents prominently include *galactose, galactosamine, galacturonic acid, sialic acid, and methylpentose*.
*   **Functions:** 
    *   **Lubrication:** The primary role is to lubricate the penile urethra during sexual arousal prior to ejaculation.
    *   **Expulsion Mechanism:** During sexual excitement, contraction of the surrounding deep transverse perineal and sphincter muscles actively squeezes the glands, expelling the clear mucus into the spongy urethra.

### Embryological Development
*   **Origin:** The bulbourethral glands arise embryologically as endodermal diverticula (outgrowths) from the epithelial lining of the pelvic part of the Urogenital sinus.
*   **Female Homologue:** They are developmentally homologous to the greater vestibular glands (Bartholin's glands) in females, which arise from the same embryonic primordium.

### Clinical Anatomy
*   **Palpation:** Under normal circumstances, they are too small to be palpated. However, in cases of severe inflammation, infection, or pathologic enlargement, the bulbourethral glands can be palpated anteriorly through the rectal wall during a digital per rectal (PR) examination.

---
**Summary Table of Bulbourethral Gland Features**

| Feature | Description |
| :--- | :--- |
| **Eponym** | Cowper's glands |
| **Location** | Deep perineal pouch (superior to perineal membrane) |
| **Duct Opening** | Bulbar part of spongy urethra (superficial perineal space) |
| **Glandular Type** | Compound tubuloalveolar |
| **Epithelium** | Simple columnar |
| **Embryological Origin** | Endoderm of the urogenital sinus |
| **Female Homologue** | Greater vestibular (Bartholin's) glands |

**Mnemonic to remember location vs. duct opening:**
*“**C**owper’s hides in the **D**eep, but leaks in the **S**pongy”*
(The gland sits in the **D**eep perineal pouch, but the duct pierces the membrane to empty into the **S**pongy urethra). 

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
