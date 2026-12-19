---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 607
---

# Iliohypogastric Nerve

### Root Value and Formation
*   **Origin:** A terminal branch of the **lumbar plexus**.
*   **Root Value:** Ventral ramus of **L1**, usually receiving a contribution from the twelfth thoracic ventral ramus (**T12**).

### Anatomical Course and Relations
The nerve follows a distinct oblique pathway from the posterior abdominal wall to the anterior abdominal wall:
1. **Emergence:** It emerges from the upper lateral border of the [[psoas major]] muscle, typically lying alongside or just superior to the ilioinguinal nerve.
2. **Posterior Abdominal Wall:** It crosses obliquely downward and laterally, passing posterior to the inferior pole of the kidney and resting directly on the anterior surface of the [[quadratus lumborum]] muscle.
3. **Lateral Abdominal Wall:** Just above the iliac crest, it pierces the posterior portion of the transversus abdominis muscle. 
4. **Anterolateral Abdominal Wall:** It then continues anteriorly within the neurovascular plane between the transversus abdominis and the internal abdominal oblique muscles.
5. **Superficial Emergence:** 
   * It pierces the internal abdominal oblique approximately **3 cm medial and 1 cm inferior** to the anterior superior iliac spine (ASIS).
   * Finally, it penetrates the aponeurosis of the external abdominal oblique about **3 cm above and medial** to the superficial inguinal ring to become superficial.

### Branches and Distribution
The nerve carries a mixture of motor and sensory fibers, distributing them as it wraps around the abdomen.

| Branch Type | Specific Branches & Target Areas | Function |
| :--- | :--- | :--- |
| **Motor Branches** | Muscular branches to the transversus abdominis and internal abdominal oblique | Motor innervation to maintain abdominal tone and increase intra-abdominal pressure. |
| **Sensory Branches** | **Lateral Cutaneous Branch:** Pierces the internal and external oblique muscles above the iliac crest. | Sensory supply to the skin of the posterolateral gluteal region. |
| | **Anterior Cutaneous Branch:** Emerges above the superficial inguinal ring. | Sensory supply to the skin over the hypogastric (pubic) region. |

### Communications
* During its course, the iliohypogastric nerve frequently connects with the **ilioinguinal nerve** and, less commonly, with the **subcostal nerve** (T12).

### Clinical Anatomy
* **Iliohypogastric Nerve Block:** During surgical repair of wounds in the anterior abdominal wall, the iliohypogastric nerve (along with the ilioinguinal nerve) can be effectively anaesthetized by introducing a needle above the anterior superior iliac spine on the spinoumbilical line.
* **Transversalis Fascia Plane (TFP) Block:** This regional anaesthetic technique targets both the inferior branches of the subcostal nerve and the iliohypogastric nerve. It is often utilized to improve analgesic coverage for proximal surgical incisions used in hip surgeries.
* **Iatrogenic Injury:** Due to its superficial course through the muscular layers of the lower abdominal wall, the nerve is at significant risk of injury or entrapment during lower abdominal incisions (e.g., appendectomy, caesarean sections, or inguinal hernia repairs). Injury can lead to localized muscle weakness or sensory disturbances (neuropathy) in the hypogastric region.

> [!warning] Diagram Alert
> course and distribution of the iliohypogastric nerve on the posterior and anterior abdominal wall

*Mnemonic:* To remember the two main branches originating from the L1 spinal root, think **"L1 gives 2 I's"** – **I**liohypogastric and **I**lioinguinal. To remember their anatomical positioning relative to each other, remember that **Hypo** is *higher* than the **Inguinal** canal (the Iliohypogastric nerve lies superior to the Ilioinguinal nerve).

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
