---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 107
---

# Umbilical Cord Histology

### General Features of the [[Umbilical Cord]]
*   The umbilical cord is the vital communicating stalk connecting the developing fetus to the [[placenta]].
*   **Dimensions:** It is approximately 50–60 cm in length and 12–20 mm in thickness at full term. 
*   **Function:** It acts as a conduit to transport oxygen and nutrients from the placenta to the fetus, while carrying deoxygenated blood and metabolic wastes from the fetal circulation back to the placenta.

> [!warning] Diagram Alert
> Transverse section of the umbilical cord showing two thick-walled umbilical arteries with star-shaped lumens, one thin-walled umbilical vein with an oval lumen, all embedded in Wharton's jelly and covered by an outer amniotic epithelium

### Histological Components
A transverse section of the umbilical cord reveals three primary components: an outer epithelial covering, a mucoid connective tissue core, and the umbilical vessels. Notably, the umbilical cord completely lacks nerves and lymphatic vessels.

#### 1. Amniotic Epithelium
*   The outermost covering of the umbilical cord is formed by the [[amnion]].
*   It is lined by a single layer of [[simple squamous epithelium]] or [[simple cuboidal epithelium]].
*   This epithelial layer allows the cord to float freely within the [[amniotic fluid]].

#### 2. Wharton's Jelly
*   **Wharton's jelly** is a mass of gelatinous, mucoid [[connective tissue]] that surrounds, supports, and protects the umbilical vessels from compression.
*   **Origin:** It is derived from the extraembryonic mesoderm of the connecting stalk that has undergone mucoid degeneration.
*   **Composition:** It consists of highly branched fibroblasts, a fine network of collagen fibers, and an abundant extracellular ground substance rich in [[hyaluronic acid]].
*   **Microscopic Appearance:** During routine H&E tissue processing, the ground substance is mostly washed away. Consequently, under the microscope, Wharton's jelly appears as empty spaces crisscrossed by collagen fibers and spindle-shaped fibroblasts possessing long, fine cytoplasmic processes.

#### 3. Umbilical Vessels
The cord typically contains **two umbilical arteries** and **one umbilical vein**. 
*   *Mnemonic:* Remember **AVA** (Artery-Vein-Artery) to easily recall the normal vessel composition (two arteries, one vein).
*   **Helical Arrangement:** The umbilical arteries have a helical or coiled course around the umbilical vein, which decreases the possibility of the vessels kinking and obstructing blood flow. 
*   **Unique Feature:** Unlike typical blood vessels in the body, the umbilical vessels **lack** a tunica adventitia.

### Detailed Microscopic Structure of Umbilical Vessels

#### Umbilical Artery (Two)
*   **Function:** Transports deoxygenated blood from the fetus to the placenta.
*   **Lumen:** Narrow and characteristically star-shaped.
*   **Tunica Intima**: Lined by simple squamous endothelium. It features distinct **subendothelial cushions**—thickened regions of connective tissue that fold the intima inwards, creating the typical star-shaped lumen.
*   **Tunica Media**: Extremely thick, consisting of circularly arranged smooth muscle cells interspaced with numerous elastic fibers and lamellae.
*   Post-birth, the strong smooth muscle and the approximation of the subendothelial cushions allow these arteries to forcefully constrict, preventing bleeding.

#### Umbilical Vein (Single)
*   **Function:** Transports oxygenated blood from the placenta to the fetus.
*   **Lumen:** Wider, regular, and generally oval-shaped.
*   **Tunica Intima**: Consists of simple squamous endothelium with a small amount of subendothelial connective tissue. **Lacks** subendothelial cushions. Possesses a well-defined internal elastic lamina.
*   **Tunica Media**: Thinner than that of the artery, composed of circularly arranged smooth muscle cells.

### Comparison: Umbilical Artery vs. Umbilical Vein

| Feature | Umbilical Artery (x2) | Umbilical Vein (x1) |
| :--- | :--- | :--- |
| **Blood Carried** | Deoxygenated | Oxygenated |
| **Wall Thickness** | Thick-walled | Thin-walled |
| **Lumen Shape** | Narrow, star-shaped (irregular) | Wide, oval (regular) |
| **Subendothelial cushions** | Present | Absent |
| **Internal elastic lamina** | Blends with media | Well-defined |

### Embryological Remnants
Depending on the level of the cross-section, two embryonic remnants might occasionally be observed within the Wharton's jelly:
1.  **Allantoic diverticulum**: A ventral projection of the hindgut into the connecting stalk. Its distal part eventually undergoes fibrosis to form the urachus.
2.  **Vitellointestinal duct**: A communication tube between the midgut and the extraembryonic [[yolk sac]] that normally obliterates before birth.

### Clinical & Applied Anatomy
*   **Obliterated Remnants:** After birth, the nonpatent, obliterated portion of the umbilical artery becomes the **medial umbilical ligament**. The umbilical vein completely obliterates after about a week and is replaced by a fibrous cord known as the **[[ligamentum teres hepatis]]** (round ligament of the liver).
*   **Umbilical Vein Transfusion:** Because the umbilical vein remains patent for at least a week post-delivery, it serves as a highly accessible site for regular blood transfusions or intravenous access in neonates, particularly in cases of hemolytic disease of the newborn.
*   **Cord Length Anomalies:** An abnormally long cord can wind around the fetal neck causing strangulation or can prolapse through the cervical canal. An abnormally short cord can cause placental detachment and difficulty during delivery.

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
