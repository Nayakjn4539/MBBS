---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 188
---

# Umbilical Cord

### General Overview
The umbilical cord is a vital communicating stalk that connects the developing fetus to the [[placenta]]. It serves as the primary conduit for the transport of oxygen and nutrients from the mother to the fetus, and the elimination of carbon dioxide and waste products from the fetal circulation back to the placenta. 

*   **Dimensions at Full Term:** Approximately 50–60 cm in length and 1–2 cm in diameter. 
*   **Macroscopic Appearance:** It exhibits marked torsion (a helical or twisted course) due to fetal movements, which decreases the possibility of kinking or tangling of the internal blood vessels. 
*   **External Covering:** It is completely ensheathed by the [[amnion]] and floats freely within the [[amniotic fluid]].

> [!warning] Diagram Alert
> transverse section of the umbilical cord showing two umbilical arteries one umbilical vein and whartons jelly covered by amniotic epithelium

### Embryological Development
The formation of the umbilical cord is directly linked to the folding of the embryonic disc during the 4th week of intrauterine life:
1.  **Tubular Investment:** As the embryo undergoes head, tail, and lateral folding, the amniotic membrane converges on the ventral surface of the embryo. This convergence forms a tubular investment that encloses the connecting stalk.
2.  **Obliteration of Coelom:** The expansion of the amniotic cavity surrounds the embryo and obliterates the extraembryonic coelom, tightly packing the enclosed structures into a single cord-like mass. 
3.  **Vascularization:** During the 3rd week, extraembryonic blood vessels develop within the connecting stalk and [[chorion]], establishing the definitive umbilical vessels.

### Components of the Umbilical Cord
The structures housed within the umbilical cord change dynamically as the fetus matures.

| Component | Early Pregnancy (Embryonic Period) | Late Pregnancy (Full Term) |
| :--- | :--- | :--- |
| **Umbilical Arteries** | 2 arteries (derived from internal iliac arteries) | 2 arteries (thick-walled, carrying deoxygenated blood) |
| **Umbilical Veins** | 2 veins (Right and Left) | 1 vein (Right disappears; left umbilical vein persists, carrying oxygenated blood) |
| **[[Connective Tissue]]** | Primary mesoderm of the connecting stalk | Wharton's jelly (mucoid connective tissue) |
| **Allantoic Diverticulum** | Ventral projection of the hindgut into the stalk | Obliterates to form the urachus (apex of [[urinary bladder]]) |
| **Vitellointestinal Duct** | Communication between midgut and [[yolk sac]] | Disappears entirely |
| **Extraembryonic Coelom** | Present at the fetal end (allows for physiological hernia) | Obliterated |

> **Mnemonic for Cord Vessels:**
> **AVA** – **A**rtery, **V**ein, **A**rtery. A normal full-term cord has 2 Arteries and 1 Vein.
> *Remember:* The **V**ein is the **V**IP (carries oxygenated blood to the baby), while the **A**rteries take waste **A**way.

### Histological Features
A transverse section of the umbilical cord reveals unique histological characteristics, distinct from other vascular structures in the body:

*   **Epithelial Covering:** The surface is lined by the amnion, which consists of a single layer of [[simple squamous epithelium]] or [[simple cuboidal epithelium]].
*   **Umbilical Arteries (Two):** 
    *   *Lumen:* Star-shaped or irregular. This is caused by the presence of specialized subendothelial cushions (connective tissue thickenings) that fold the tunica intima.
    *   *Wall:* Thick tunica media composed of circular smooth muscle cells and interspersed elastic fibers. 
*   **Umbilical Vein (One):**
    *   *Lumen:* Wide, regular, and oval-shaped. Lacks subendothelial cushions.
    *   *Wall:* Comparatively thinner than the arteries, with a tunica media of circular smooth muscle and a well-defined internal elastic lamina.
*   **Absence of Adventitia:** Unlike most blood vessels, umbilical vessels uniquely lack a tunica adventitia.
*   **Wharton's jelly:** A gelatinous, mucoid connective tissue embedding the vessels. It consists of highly branched fibroblasts, a fine meshwork of collagen fibers, and abundant ground substance rich in [[hyaluronic acid]].
*   **Neurological & Lymphatic Status:** The umbilical cord completely lacks both nerves and lymphatic vessels.

### Applied and Clinical Anatomy
*   **Single Umbilical Artery:** In about 1% of pregnancies, the left umbilical artery fails to form or degenerates, leaving only one artery. This is strongly associated with other major fetal anomalies and requires thorough ultrasound screening.
*   **Velamentous Insertion:** The umbilical cord inserts into the fetal membranes rather than directly into the placental disc. The vessels run unprotected through the membranes before reaching the placenta, leaving them highly vulnerable to rupture (vasa previa), which can lead to fatal fetal hemorrhage.
*   **Battledore Placenta:** A marginal insertion where the cord attaches to the very edge of the placenta.
*   **Postnatal Remnants:** 
    *   After birth, the umbilical vein obliterates to become the ligamentum teres of liver (round ligament).
    *   The non-patent, obliterated portions of the umbilical arteries form the medial umbilical ligaments.
    *   The allantoic diverticulum becomes the urachus (or median umbilical ligament).
*   **Cord Length Complications:** An abnormally long cord can loop around the fetal neck (nuchal cord), causing strangulation or distress during delivery. An excessively short cord can result in premature placental detachment or delayed descent of the fetus.
*   **Cord Blood Therapies:** Blood retained in the cord is a rich source of hematopoietic stem cells used in treating [[leukemia]], genetic diseases, and cardiovascular conditions. The surrounding Wharton's jelly is also a rich source of mesenchymal stem cells.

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
