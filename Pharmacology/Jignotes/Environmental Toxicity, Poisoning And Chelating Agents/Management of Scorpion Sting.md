---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1384
---

# Management of Scorpion Sting

### Pathophysiology of Scorpion Envenomation
Scorpions belong to the class Arachnida. The injected scorpion venom is highly complex, exhibiting both **neurotoxic** and **cardiotoxic** properties. The severity of the envenomation is directly dependent on the quantum of venom injected. 

The core mechanism of systemic toxicity involves the simultaneous, massive stimulation of both divisions of the [[autonomic nervous system]]:
*   **Sympathetic nervous system overstimulation:** Leads to a massive catecholamine surge.
*   **Parasympathetic nervous system overstimulation:** Leads to a massive acetylcholine surge.

### Clinical Manifestations
The simultaneous autonomic discharge results in a unique and potentially life-threatening clinical picture.
*   **Sympathetic effects:** Severe [[Systemic hypertension|hypertension]], [[tachycardia]], and life-threatening [[Hemodynamic Pulmonary Edema\|pulmonary edema]].
*   **Parasympathetic effects:** Profound [[bradycardia]], excessive salivation, sweating, and [[priapism]].

**Mnemonic for Clinical Features:**
Think **"BP-BP"** to remember the hallmark signs of a severe [[scorpion sting]]:
*   **B**radycardia
*   **P**riapism
*   **B**lood Pressure extremely high (hypertension)
*   **P**ulmonary edema

### Pharmacological Management

#### 1. Alpha-Adrenergic Blockers (Vasodilators)
The mainstay of therapy for the severe cardiovascular manifestations is the reversal of sympathetic overactivity.
*   **[[Prazosin]]:** This selective alpha-1 blocker is considered the **drug of choice** for scorpion sting envenomation. By blocking alpha-1 receptors, it directly counteracts the severe hypertension and relieves the cardiovascular burden by reducing both preload and afterload, effectively treating and preventing pulmonary edema.
*   **[[Phentolamine]]:** A non-selective alpha blocker that can be administered intravenously as an alternative in severe, refractory cases of hypertension.

#### 2. Anticholinergic Agents
*   **[[Atropine]]:** Administered strictly to manage severe parasympathetic overstimulation, particularly to reverse profound bradycardia and to dry up excessive respiratory and oral secretions.

#### 3. Specific Antivenom Therapy
*   **Centruroides immune F(ab')2:** This is a specific antivenom utilized primarily for envenomations by the bark scorpion (*Centruroides* species). It rapidly binds and neutralizes the circulating toxin and is highly indicated for severe systemic toxicity to quickly reverse neurological and somatic motor symptoms.

> [!warning] Diagram Alert
> Flowchart illustrating the autonomic effects of scorpion venom and the step-by-step targeted pharmacological interventions

### Summary of Scorpion Sting Treatment

| Clinical Target / Symptom | Drug of Choice / Intervention | Mechanism / Rationale |
| :--- | :--- | :--- |
| **Sympathetic Overactivity** (hypertension, pulmonary edema) | Prazosin | Alpha-1 blocker; reduces systemic vascular resistance, preload, and afterload |
| **Severe Refractory Hypertension** | Phentolamine | Non-selective alpha blocker; causes rapid vasodilation |
| **Parasympathetic Overactivity** (bradycardia, excessive secretions) | Atropine | Anticholinergic; competitively blocks muscarinic receptors |
| **Specific Envenomation** (e.g., *Centruroides* species) | Centruroides immune F(ab')2 | Specific antivenom; directly neutralizes circulating venom toxins |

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
