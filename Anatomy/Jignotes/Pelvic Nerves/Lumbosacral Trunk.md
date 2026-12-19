---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Nerves
up: 702
---

# Lumbosacral Trunk

### Formation and Root Value
The **lumbosacral trunk** is a thick nerve bundle that serves as a vital connecting link between the [[lumbar plexus]] and the [[sacral plexus]]. 
*   **Root Value:** It is formed by the union of the descending branch of the ventral ramus of the **L4** spinal nerve and the entire ventral ramus of the **L5** spinal nerve.
*   **Nervi Furcalis:** Because the ventral ramus of the L4 nerve contributes to the formation of both the lumbar plexus (superiorly) and the sacral plexus (inferiorly via the lumbosacral trunk), it is uniquely termed the *nervi furcalis* (forked nerve). 

### Course and Anatomical Relations
The lumbosacral trunk follows a precise pathway from the posterior abdominal wall into the true pelvis:
1.  **Origin:** It emerges medial to the [[psoas major]] muscle on the posterior abdominal wall.
2.  **Descent:** It descends into the pelvis by passing over the bony **ala of the sacrum**. 
3.  **Pelvic Brim:** It crosses the pelvic brim lying immediately anterior to the [[sacroiliac joint]].
4.  **Vascular Relations:** During its descent, it lies posterior to the common iliac vessels.
5.  **Termination:** Deep within the pelvic cavity, it joins the first sacral ventral ramus (S1) to participate in the formation of the sacral plexus.

> [!warning] Diagram Alert
> Course and relations of the lumbosacral trunk descending over the ala of the sacrum to join the sacral plexus

### Structures on the Ala of the Sacrum
As the lumbosacral trunk courses over the ala of the sacrum, it is intimately related to several important neurovascular structures. 

**Mnemonic:** Remember **OILS** for the structures lying on the ala of the sacrum, arranged from *Lateral* to *Medial*:
*   **O** – Obturator nerve
*   **I** – Iliolumbar artery
*   **L** – **Lumbosacral trunk**
*   **S** – Sympathetic chain

| Position | Structure | Relation to Lumbosacral Trunk |
| :--- | :--- | :--- |
| **Most Lateral** | Obturator nerve | Lies lateral to the trunk |
| **Intermediate Lateral** | Iliolumbar artery | Lies lateral to the trunk |
| **Central** | **Lumbosacral trunk** | - |
| **Most Medial** | Sympathetic chain | Lies medial to the trunk |

### Clinical Anatomy
*   **Vulnerability to Compression:** Because the lumbosacral trunk lies directly against the rigid bone of the sacral ala and the sacroiliac joint, it is highly susceptible to compression. 
*   **Obstetric Injury:** During a difficult vaginal delivery (especially with a large fetal head or forceps delivery), the fetal head can compress the lumbosacral trunk against the sacral ala, leading to temporary neurological deficits in the lower limb (such as foot drop, since L4 and L5 fibers heavily contribute to the common peroneal nerve).
*   **Pelvic Malignancies:** Tumors arising from pelvic organs or metastases in the local lymph nodes can invade or compress the lumbosacral trunk, resulting in severe radiating pain and motor deficits in the lower limb.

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
