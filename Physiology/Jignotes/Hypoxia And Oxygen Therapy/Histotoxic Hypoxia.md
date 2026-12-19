---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 578
---

# Histotoxic Hypoxia

**Definition**
Histotoxic hypoxia is a specific classification of [[hypoxia]] in which the amount of oxygen delivered to the tissues is completely adequate, but the tissue cells cannot extract or utilize the supplied oxygen due to the action of a toxic agent. 

**Mechanism of Action**
*   The fundamental defect lies within the cellular machinery responsible for [[Glycogen Storage|energy production]].
*   Toxic agents, most notably cyanide, inactivate essential cellular oxidation enzymes such as cytochrome oxidase.
*   Because the cellular enzymes are paralyzed, the tissues are unable to utilize oxygen, leading to severely affected tissue oxygenation, subsequent tissue edema, and potentially death.

**Blood Gas Profile in Histotoxic Hypoxia**
Because the tissue cells fail to extract oxygen from the blood, the partial pressures of oxygen in the vasculature present a unique profile compared to other forms of hypoxia:

| Parameter | Finding in Histotoxic Hypoxia |
| :--- | :--- |
| **Arterial PO2** | Normal or Increased |
| **Venous PO2** | Normal or Increased |
| **Oxygen Delivery** | Adequate |
| **Cellular Oxygen Utilization**| Defective / Halted |

**Common Causes**
*   **[[Cyanide poisoning]]:** The most classic and prominent cause of this condition.
*   **[[Folate#Toxicity|Toxicity]] and vitamin deficiency:** Other conditions that diminish the cellular metabolic capacity to utilize oxygen.

> [!warning] Diagram Alert
> flowchart showing normal oxygen delivery from a capillary to a cell, but failure of utilization at the mitochondria due to cyanide blocking cytochrome oxidase

**Clinical Management and Treatment**
*   **Ineffectiveness of Standard Oxygen:** Conventional [[oxygen therapy]] is generally of no use in histotoxic hypoxia because the core issue is not a lack of oxygen delivery, but the inability of the cell to utilize it.
*   **Hyperbaric oxygen therapy:** While standard normobaric oxygen is unhelpful, hyperbaric oxygen therapy can be useful in specific cases like cyanide poisoning.
*   **Specific Antidote Therapy for Cyanide poisoning:**
    1.  Administer methylene blue or nitrites.
    2.  These agents intentionally convert normal [[hemoglobin]] into methemoglobin.
    3.  Methemoglobin possesses a high affinity for cyanide and reacts with it to form cyanmethemoglobin, which is a non-toxic compound that can be safely eliminated.

**Mnemonic**
> **"M & Ns make Met-Hb to Catch Cyanide"**
> **M**ethylene blue & **N**itrites convert hemoglobin to **Met-Hb** (methemoglobin), which safely **C**atches the cyanide as cyanmethemoglobin.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
