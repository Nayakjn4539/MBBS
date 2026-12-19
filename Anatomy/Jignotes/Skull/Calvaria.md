---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1053
---
# Calvaria

### Calvaria (Skull Cap / Cranial Vault)

The calvaria, also known as the skull cap or the upper part of the neurocranium, acts as the protective bony vault that encloses the brain. It forms the superior portion of the cranium and contrasts structurally and developmentally with the base of the skull.

#### Bones of the Calvaria
The calvaria is primarily composed of flat bones that are firmly united by immobile fibrous joints called sutures. 
*   **Frontal Bone:** Forms the anterior portion (forehead).
*   **Parietal Bones (paired):** Form the prominent bulging sides and the roof of the cranial vault.
*   **Occipital Bone (squamous part):** Forms the posterior and inferior portion of the vault.
*   **Temporal Bones (squamous part):** Contribute to the lower lateral aspects of the calvaria.

**Mnemonic to remember the bones forming the calvaria:**
**FOPS** 
*   **F**rontal
*   **O**ccipital (squamous part)
*   **P**arietal
*   **S**quamous temporal

#### Ossification and Development
Unlike the base of the skull, which undergoes a two-stage intracartilaginous ossification, the bones of the calvaria develop via intramembranous ossification. This is a quicker, single-stage process where bone develops directly from mesenchymal connective tissue.
*   **At Birth:** The skull comprises only a single table of bone. The bones are separated by unossified membranous gaps known as fontanelles.
*   **Childhood:** By about 4 years of age, the single bone layer differentiates into two distinct tables separated by spongy bone.

#### Structural Layers of the Calvarial Bones
The bones of the calvaria are highly specialized to provide maximum protection with minimal weight. They consist of three distinct layers:
1.  **Outer Table:** Made of dense compact bone. It is thick, resilient, and tough, allowing it to withstand external trauma without immediately shattering.
2.  **Diplöe:** The middle layer composed of spongy (cancellous) bone. It is filled with red bone marrow, which is actively involved in hemopoiesis (forming red blood cells, white blood cells, and platelets). It also houses large, thin-walled diploic veins that drain the formed blood cells into neighboring veins.
3.  **Inner Table:** Made of compact bone, but it is characteristically thin and brittle. 

> [!warning] Diagram Alert
> Cross-section of a flat cranial bone showing the outer table, spongy diploe with diploic veins, and the inner table

#### External Surface Features (Norma Verticalis)
When viewed from above (Norma Verticalis), the calvaria is generally oval-shaped, being wider posteriorly than anteriorly. 

| Landmark/Suture | Description |
| :--- | :--- |
| **Coronal Suture** | Serrate suture articulating the frontal bone with the two parietal bones. |
| **Sagittal Suture** | Serrate suture articulating the two parietal bones in the midline. |
| **Lambdoid Suture** | Denticulate suture between the posterior margins of the parietal bones and the occipital bone. |
| **Bregma** | The meeting point of the coronal and sagittal sutures. Site of the anterior fontanelle in infants. |
| **Lambda** | The meeting point of the sagittal and lambdoid sutures. Site of the posterior fontanelle in infants. |
| **Vertex** | The highest point on the sagittal suture. |
| **Parietal Eminence** | The area of maximal convexity on each parietal bone. |

#### Internal Surface Features
The internal (endocranial) surface of the calvaria is concave and presents several markings produced by the structures it houses:
*   **Vascular Markings:** Branching grooves formed by the meningeal vessels (e.g., middle meningeal artery).
*   **Venous Sinus Grooves:** A prominent midline sagittal sulcus lodges the superior sagittal sinus.
*   **Arachnoid Foveolae:** Small depressions near the sagittal sulcus that lodge the arachnoid granulations involved in the reabsorption of cerebrospinal fluid.
*   **Dural Attachments:** The frontal crest and the lips of the sagittal sulcus provide firm attachment points for the [[falx cerebri]], a sickle-shaped fold of dura mater.
*   **Cerebral Impressions:** Shallow impressions corresponding to the cerebral gyri. These become abnormally prominent in clinical cases of chronically raised intracranial tension.

#### Clinical Anatomy
*   **Skull Fractures:** The skull's elasticity, rounded shape, and construction from secondary elastic arches help prevent fractures. However, because the inner table is thinner and more brittle than the outer table, blunt force trauma often causes more extensive fracturing and splintering of the inner table. Occasionally, the inner table may fracture while the outer table remains completely intact.
*   **Emissary Veins:** The calvaria is pierced by several foramina (e.g., parietal and mastoid foramina) that transmit [[emissary veins]]. These valveless veins connect the extracranial venous system (scalp veins) to the intracranial dural venous sinuses, serving to equalize pressure. Clinically, they act as potential pathways for the spread of extracranial infections directly into the cranial cavity. 
*   **Clinical Significance of Fontanelles:** In neonates, the fontanelles allow the cranial bones to override during vaginal delivery (molding) to reduce the head size. Postnatally, a bulging anterior fontanelle is a classic sign of raised intracranial pressure, whereas a depressed fontanelle indicates severe dehydration.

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
