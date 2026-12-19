---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 853
---

# Ilioinguinal Nerve

### Origin and Root Value
The ilioinguinal nerve is a prominent branch of the [[lumbar plexus]] that originates primarily from the ventral ramus of the first lumbar spinal nerve (L1). It frequently receives additional nerve fiber contributions from the twelfth thoracic ventral ramus (subcostal nerve) or the second lumbar ventral ramus.

### Anatomical Course and Relations
The path of the ilioinguinal nerve involves a highly specific trajectory along the posterior and anterolateral abdominal wall before reaching the groin:
1. **Emergence:** It emerges from the lateral border of the [[psoas major]] muscle, running alongside or just inferior to the iliohypogastric nerve.
2. **Posterior Abdominal Wall:** The nerve passes obliquely and laterally across the anterior aspect of the quadratus lumborum muscle and the superior portion of the iliacus muscle.
3. **Anterolateral Abdominal Wall:** It enters the transversus abdominis muscle at a specific topographic landmark—approximately 3 cm medial and 4 cm inferior to the anterior superior iliac spine. 
4. **Inguinal Region:** It pierces the internal abdominal oblique muscle further inferiorly and traverses the remainder of the [[inguinal canal]]. Within the canal, it lies superficial to the spermatic cord in males, or the round ligament of the uterus in females.
5. **Termination:** The nerve emerges through the superficial inguinal ring and immediately divides into its terminal cutaneous branches. 

| Anatomical Region | Key Landmarks and Relations |
| :--- | :--- |
| **Origin** | Inside the substance of the psoas major muscle (L1 ventral ramus) |
| **Posterior Wall** | Anterior to quadratus lumborum and superior iliacus |
| **Lateral Wall** | Pierces transversus abdominis and internal abdominal oblique |
| **Inguinal Canal** | Runs superficial to the spermatic cord / round ligament of the uterus |
| **Exit** | Leaves via the superficial inguinal ring |

> [!warning] Diagram Alert
> Flowchart detailing the anatomical course of the ilioinguinal nerve from the lumbar plexus to its terminal cutaneous branches

### Branches and Innervation
The ilioinguinal nerve has a mixed functional composition, providing both motor and sensory innervation.

*   **Motor Innervation:** As it courses through the abdominal wall, it supplies motor branches to the internal abdominal oblique muscle.
*   **Sensory Innervation:** After exiting the superficial inguinal ring, its terminal cutaneous branches provide sensory innervation to the skin of the upper medial aspect of the thigh, as well as the skin of the external genitalia (the anterior scrotum in males and mons pubis/labia majora in females). 
*   **Communications:** In the region near the anterior superior iliac spine, a communicating branch may connect the ilioinguinal nerve with the iliohypogastric nerve or the lateral femoral cutaneous nerve.

> **Mnemonic for the Lumbar Plexus Branches:**
> *To remember the major branches of the lumbar plexus in descending order:*
> **I** **I**nvariably **G**et **L**eftovers **O**n **F**ridays
> 1. **I**liohypogastric (L1)
> 2. **I**lioinguinal (L1)
> 3. **G**enitofemoral (L1, L2)
> 4. **L**ateral femoral cutaneous (L2, L3)
> 5. **O**bturator (L2, L3, L4)
> 6. **F**emoral (L2, L3, L4)

### Clinical Anatomy
*   **Regional Nerve Block:** The ilioinguinal nerve can be readily blocked by administering a local anesthetic injection at the specific site where it enters the transversus abdominis muscle (approximately 3 cm medial and 4 cm inferior to the anterior superior iliac spine in an adult). 
*   **Iatrogenic Injury:** Due to its intimate relationship with the inguinal canal and superficial location, the nerve is at high risk for entrapment or damage during surgical repairs of groin hernias, which can result in localized neuropathies or chronic groin pain.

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
