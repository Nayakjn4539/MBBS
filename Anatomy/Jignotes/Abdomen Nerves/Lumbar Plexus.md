---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 606
---

# Lumbar Plexus

### Formation and Location
The lumbar plexus is a major somatic nerve plexus situated in the posterior abdominal wall. 
*   **Formation:** It is formed by the ventral rami of the upper four lumbar spinal nerves (L1, L2, L3, and a part of L4). 
*   **Contributions:** The first lumbar nerve (L1) frequently receives a contribution from the subcostal nerve (T12). The fourth lumbar nerve (L4) bifurcates; one part joins the lumbar plexus, while the other part joins the L5 ventral ramus to form the lumbosacral trunk, which contributes to the sacral plexus. 
*   **Location:** The plexus is formed deep within the substance of the posterior part of the psoas major muscle. 

### Divisions and Branches
Within the psoas major muscle, the ventral rami of the lumbar nerves (specifically L2, L3, and L4) divide into **anterior (ventral)** and **posterior (dorsal)** divisions. The branches of the lumbar plexus are derived from these divisions to supply the anterolateral abdominal wall, external genitalia, and the lower limb.

| Nerve | Root Value | Division | Key Topographical Relations & Notes |
| :--- | :--- | :--- | :--- |
| **Iliohypogastric** | L1 | Ventral & Dorsal | Forms the posterior relation of the kidney. |
| **Ilioinguinal** | L1 | Ventral & Dorsal | Runs below the iliohypogastric nerve; supplies the lowest part of the anterior abdominal wall. |
| **Genitofemoral** | L1, L2 | Ventral | Pierces the psoas major anteriorly; forms the posterior relation of the [[ureter]]. |
| **Lateral Cutaneous Nerve of Thigh** | L2, L3 | Dorsal | Supplies the skin over the anterolateral aspect of the thigh. |
| **[[Femoral Nerve]]** | L2, L3, L4 | Dorsal | The largest branch of the plexus; chief nerve of the anterior compartment of the thigh. |
| **[[Obturator Nerve]]** | L2, L3, L4 | Ventral | Chief nerve of the medial (adductor) compartment of the thigh. |
| **Accessory Obturator** | L3, L4 | Ventral | Inconstant branch present in a small percentage of individuals. |

### Emergence from the Psoas Major Muscle
The branches of the lumbar plexus exit the psoas major muscle from three specific locations:
1.  **Lateral Border:** Iliohypogastric, Ilioinguinal, Lateral cutaneous nerve of thigh, and Femoral nerve.
2.  **Medial Border:** Obturator nerve and the lumbosacral trunk.
3.  **Anterior Surface:** Genitofemoral nerve.

> [!warning] Diagram Alert
> Schematic drawing showing the formation of the lumbar plexus from L1 to L4 spinal nerves, their ventral and dorsal divisions, and the resulting branches emerging relative to the psoas major muscle borders

### Clinical Anatomy
*   **Meralgia Paresthetica:** If the lateral cutaneous nerve of the thigh is compressed or entrapped as it pierces the inguinal ligament, it leads to pain, tingling, numbness, and anesthesia over the anterolateral aspect of the thigh.
*   **Referred Pain from Pelvic/Abdominal Pathology:** Inflammatory processes (such as a retrocaecal appendicitis or diverticular abscess) can occur in the retroperitoneal tissues immediately anterior to the psoas major muscle. This inflammation can irritate branches of the lumbar plexus, causing referred pain or sensory disturbances distributed to the skin of the thigh, hip, or buttock. 
*   **Iatrogenic Injury or Retroperitoneal Masses:** The deep and protected location of the lumbar plexus means it is rarely injured by direct superficial trauma. However, it can be involved in retroperitoneal pathology (like a psoas abscess secondary to tuberculosis of the lumbar spine), invaded by pelvic malignancies, or injured iatrogenically during surgical approaches to the retroperitoneal space or lateral spine.

### Mnemonic for Lumbar Plexus Branches
To remember the major branches of the lumbar plexus in descending order from L1 to L4:
**"I, I Get Leftovers On Fridays"**
*   **I** = **I**liohypogastric
*   **I** = **I**lioinguinal
*   **G** = **G**enitofemoral
*   **L** = **L**ateral cutaneous nerve of thigh
*   **O** = **O**bturator
*   **F** = **F**emoral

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
