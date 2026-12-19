---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 667
---

# Sigmoid Colon

The sigmoid colon (also known as the pelvic colon) is the distal portion of the large intestine, connecting the descending colon to the rectum. It is characterized by its sinuous, "S-shaped" loop and its location predominantly within the lesser pelvis.

### Anatomical Dimensions and Extent
*   **Length:** Approximately 37.5 cm long (though occasionally very short and taking a straight course).
*   **Origin:** Begins at the pelvic brim as a continuation of the descending colon.
*   **Termination:** Ends at the level of the third piece of the sacrum (S3 vertebra), where it becomes continuous with the rectum.

### Macroscopic Features
*   **Mobility:** It is suspended by a triangular fold of peritoneum known as the [[sigmoid mesocolon]], making it a highly mobile segment of the gut.
*   **Taeniae Coli:** The three longitudinal muscle bands (taeniae coli) are noticeably wider here than elsewhere in the colon. At the distal end of the sigmoid colon, they coalesce to form a complete, continuous circumferential longitudinal muscle layer for the rectum.
*   **Appendices Epiploicae:** These fat-filled peritoneal pockets (omental appendices) are particularly prominent and abundant along the sigmoid colon. 

> [!warning] Diagram Alert
> Anatomical position and sinuous loop of the sigmoid colon within the pelvic cavity, demonstrating its transition into the rectum at S3

### The Sigmoid Mesocolon
The sigmoid colon hangs down into the pelvis over the urinary bladder (and uterus in females), suspended by the sigmoid mesocolon. 
*   **Shape:** It has an inverted **'V'** shaped root.
*   **Apex:** The apex of the 'V' lies over the left ureter at the termination of the left common iliac artery.
*   **Left Limb:** Attaches along the upper half of the left external iliac artery.
*   **Right Limb:** Extends downwards and medially to the posterior pelvic wall, ending in the median plane at the level of the S3 vertebra.
*   **Contents:** The left limb contains the sigmoid vessels; the right limb contains the superior rectal vessels, along with associated nerves and lymph nodes.

### Anatomical Relations
Between its fixed junctions (with the descending colon and the rectum), the relations of the sigmoid colon are highly variable due to its mobility. It is generally covered by coils of the small intestine.

| Surface/Aspect | Related Anatomical Structures |
| :--- | :--- |
| **Posterior** | Left external and internal iliac vessels, left gonadal vessels, left ureter, piriformis muscle, and the sacral plexus. |
| **Lateral** | Left external iliac vessels, obturator nerve, ovary (in females) or ductus deferens (in males), and the lateral pelvic wall. |
| **Anteroinferior** | **Males:** Urinary bladder.<br>**Females:** Uterus and urinary bladder. |
| **Superior & Right** | Loops of the ileum. |

*Note on fascial planes:* The gonadal vessels and left ureter lie in a distinct fascial plane (the inferior extension of the renal fascia) that is completely separate from the sigmoid mesocolon. This provides a safe, recognizable plane during surgical resections.

> **Mnemonic for Posterior Relations of the Sigmoid Colon:**
> **PIGS U**nderneath
> *   **P**iriformis muscle / **P**lexus (Sacral)
> *   **I**liac vessels (Left internal and external)
> *   **G**onadal vessels (Left)
> *   **S**acral plexus
> *   **U**reter (Left)

### Blood Supply
The sigmoid colon is supplied and drained by the vascular network of the hindgut.

*   **Arterial Supply:** Supplied by the **sigmoid arteries** (usually 2 to 4 branches), which arise from the [[inferior mesenteric artery]]. These arteries pass downwards and to the left to supply the descending and sigmoid colon. They anastomose with each other, and the lowest sigmoid branch forms a critical anastomosis with the superior rectal artery.
*   **Venous Drainage:** Venous blood is drained by the **sigmoid veins**, which are tributaries to the inferior mesenteric vein. This venous blood ultimately drains into the portal venous system.

### Innervation
The innervation of the sigmoid colon is autonomic, deriving from both sympathetic and parasympathetic sources:

*   **Sympathetic:** Fibers are largely vasomotor and generally inhibitory to the colonic musculature. 
*   **Parasympathetic:** Fibers act as motor nerves to the colon. 
*   **Pain Pathways:** Unlike the proximal gastrointestinal tract, pain impulses from the sigmoid colon (and rectum) travel alongside parasympathetic fibers through the pelvic splanchnic nerves (S2, S3, S4) to reach the central nervous system.

### Embryological Development
The sigmoid colon develops exclusively from the embryonic hindgut. This embryological origin dictates its blood supply (inferior mesenteric artery) and its parasympathetic innervation (pelvic splanchnic nerves).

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
