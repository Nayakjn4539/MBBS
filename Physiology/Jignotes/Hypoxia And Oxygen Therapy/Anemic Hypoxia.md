---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 576
---

# Anemic Hypoxia

Anemic Hypoxia is a classification of tissue hypoxia characterized by a normal arterial partial pressure of oxygen ($pO_2$), but a significantly reduced capacity of the blood to carry oxygen. In this state, the amount of functional [[Hemoglobin]] available to transport oxygen to the tissues is inadequate. 

### Mechanism of Action
In Anemic Hypoxia, the $pO_2$ of inspired air is normal, resulting in a normal arterial $pO_2$. However, because the actual oxygen-carrying vehicle (functional Hemoglobin) is either decreased in quantity or chemically altered, the total oxygen content of the blood is drastically reduced. Consequently, an inadequate amount of oxygen is delivered to the tissues, leading to cellular hypoxia.

> [!warning] Diagram Alert
> flowchart showing normal arterial pO2 but decreased oxygen saturation and total oxygen content leading to tissue hypoxia

### Major Causes of Anemic Hypoxia

| Cause | Pathophysiology | Key Features |
| :--- | :--- | :--- |
| **[[Definition and Classification of Anemia\|Anemia]]** | An absolute decrease in the concentration of Hemoglobin or red blood cell mass (e.g., due to hemorrhage). | Total oxygen-carrying capacity drops, but oxygen saturation of the remaining functional Hemoglobin remains normal. |
| **[[Carbon Monoxide Poisoning]]** | [[Carbon monoxide]] (CO) binds to Hemoglobin to form Carboxyhemoglobin (COHb). CO has an affinity for Hb that is 210 times greater than that of $O_2$. | Competitively prevents $O_2$ from binding. Causes a characteristic **cherry-red** coloration of the skin, nailbeds, and mucous membranes. |
| **[[Methemoglobinemia\|Methemoglobinemia]]** | The normal ferrous iron ($Fe^{2+}$) in Hemoglobin is oxidized to ferric iron ($Fe^{3+}$), forming Methemoglobin. | Methemoglobin is dark-colored and cannot reversibly bind or transport oxygen. |

*Mnemonic to remember the causes of Anemic Hypoxia:* 
Think of your oxygen supply getting hit by a **MAC** truck:
**M** - Methemoglobin
**A** - Anemia
**C** - Carbon Monoxide Poisoning

### Pathophysiological Effects and Compensation

*   **Resting Compensation:** In cases of mild to moderate Anemia, oxygen delivery to tissues at rest may not be severely compromised. This is due to a compensatory increase in the production of [[Oxygen Transport in Blood|2,3-DPG]] within the red blood cells, which facilitates the release of oxygen to the tissues.
*   **Exercise Intolerance:** Because the baseline oxygen delivery is already maximized by compensatory mechanisms, affected patients have a severely limited ability to deliver additional $O_2$ and will rapidly develop profound [[Hypoxia]] during physical exertion.
*   **The Left Shift:** In Carbon Monoxide Poisoning, not only does CO take up space on the Hemoglobin molecule, but it also alters the molecular structure of the remaining oxygen-binding sites. This causes a **leftward shift** of the [[Oxygen-Hemoglobin Dissociation Curve]], meaning the Hemoglobin holds onto its remaining oxygen much more tightly, severely impairing oxygen release at the tissue level.

> [!warning] Diagram Alert
> graph showing the leftward shift of the oxygen-hemoglobin dissociation curve in the presence of carboxyhemoglobin compared to normal and anemic blood

### Oxygen Therapy in Anemic Hypoxia

The effectiveness of standard [[Oxygen Therapy]] varies depending on the underlying cause of the Anemic Hypoxia. Overall, standard oxygen administration is considered approximately 70% useful for this class of hypoxia.

*   **Standard Oxygen Delivery:** Providing 100% $O_2$ via mask is generally of moderate to great value, as it maximizes the saturation of whatever functional Hemoglobin is left and slightly increases the amount of dissolved oxygen in the plasma.
*   **Hyperbaric Oxygen Therapy**: This is the primary and most highly effective treatment for Carbon Monoxide Poisoning and severe blood loss anemia. By placing the patient in a closed tank with 100% $O_2$ at 2-3 atmospheres of pressure, the amount of dissolved oxygen in the arterial blood can increase to the point that arterial $pO_2$ exceeds 2000 mm Hg. This process dissolves enough oxygen directly into the [[Blood|blood plasma]] (up to 6 mL/dL of blood) to adequately supply the tissues with oxygen, completely bypassing the need for functional Hemoglobin.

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
