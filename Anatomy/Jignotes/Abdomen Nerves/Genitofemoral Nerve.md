---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 608
---

# Genitofemoral Nerve

**Root Value and Formation**
The genitofemoral nerve arises from the ventral divisions of the ventral primary rami of the **L1 and L2** segments of the spinal cord. It is a prominent branch of the [[Lumbar plexus]]. 

**Course and Relations**
*   **Origin:** The nerve forms within the substance of the Psoas major muscle.
*   **Emergence:** It is unique because it pierces the anterior surface of the psoas major muscle to emerge into the abdominal cavity. Remarkably, despite piercing the muscle, it *does not* supply the psoas major (an exception to Hilton's law).
*   **Descent:** It runs downwards directly on the anterior surface of the psoas major, deep to the parietal peritoneum.
*   **Important Relation:** As it descends on the posterior abdominal wall, it forms a direct posterior relation to the ureter. 
*   **Termination:** Superior to the inguinal ligament, the nerve divides into its two terminal branches: the genital branch and the femoral branch.

> [!warning] Diagram Alert
> Anterior view of the posterior abdominal wall showing the lumbar plexus, specifically the genitofemoral nerve piercing the anterior surface of the psoas major muscle and dividing into its genital and femoral branches

### Branches and Distribution

The nerve bifurcates into two branches with distinct modalities and pathways:

**1. Genital Branch**
*   **Course:** Enters the inguinal canal through the deep inguinal ring and becomes one of the constituents of the [[Spermatic cord]] in males (or accompanies the round ligament of the uterus in females). 
*   **Distribution:** 
    *   *Motor:* Supplies the cremaster muscle.
    *   *Sensory:* Carries sensory innervation from the skin of the scrotum in males and the labia majora/perineum in females.

**2. Femoral Branch**
*   **Course:** Passes deep to the inguinal ligament to enter the thigh.
*   **Distribution:** 
    *   *Sensory:* Exclusively supplies the skin over the upper medial aspect of the thigh (over the femoral triangle).

### Summary of Distribution

| Branch | Modality | Target Structures Supplied |
| :--- | :--- | :--- |
| **Genital Branch** | Motor & Sensory | *Motor:* Cremaster muscle <br> *Sensory:* Skin of the scrotum / labia majora and perineum |
| **Femoral Branch** | Sensory | *Sensory:* Skin over the upper anterior thigh (femoral triangle) |

### Clinical Anatomy

**Cremasteric Reflex**
The genitofemoral nerve is clinically highly significant because it forms both limbs of the Cremasteric reflex, a superficial reflex tested by lightly stroking the skin of the upper medial thigh. 
*   **Afferent Limb (Sensory):** The stimulus is carried from the skin of the medial thigh via the *femoral branch* of the genitofemoral nerve to the L1-L2 spinal segments.
*   **Efferent Limb (Motor):** The motor response is carried via the *genital branch* of the genitofemoral nerve, causing contraction of the cremaster muscle and the consequent elevation of the testis on the ipsilateral side.

> **Mnemonic:** To remember the limbs of the Cremasteric Reflex:
> **A.F. E.G.** 
> **A**fferent is **F**emoral (feels the touch)
> **E**fferent is **G**enital (generates the pull)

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
