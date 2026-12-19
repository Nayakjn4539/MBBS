---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1154
---
# Teeth

### Dentition Overview
Humans exhibit a *diphyodont* dentition, meaning teeth are replaced only once throughout an individual's lifetime. The dentition is divided into two sets: 
*   **Deciduous (Milk) Teeth:** Total of 20 teeth. Each jaw quadrant contains 2 Incisors, 1 Canine, and 2 Molars. 
*   **Permanent Teeth:** Total of 32 teeth. Each jaw quadrant contains 2 Incisors, 1 Canine, 2 Premolars, and 3 Molars.

### Gross Anatomy of a Tooth
Each tooth is structurally divided into three distinct anatomical regions:
1.  **Crown:** The part projecting above the gum line into the oral cavity. The *clinical crown* is the portion of enamel that is visible.
2.  **Root:** The hidden portion embedded within the bony alveolar socket of the maxilla or mandible.
3.  **Neck:** The slightly constricted junction where the crown and the root meet.

> [!warning] Diagram Alert
> sagittal section of a tooth showing crown root neck enamel dentine cementum and pulp cavity

### Microscopic Structure (Histology)
The tooth is composed of four specialized zones:

| Zone | Characteristics & Composition |
| :--- | :--- |
| **Enamel** | The hardest substance in the human body, composed of 96–98% calcium hydroxyapatite. It covers the crown and consists of rod-shaped prisms. Shows *contour lines of Retzius* (growth lines) and alternating light/dark *Lines of Schreger*. |
| **Dentine** | Forms the major bulk of the tooth, lying deep to the enamel in the crown and cementum in the root. Contains spiral tubules housing protoplasmic processes. |
| **Cementum** | A bone-like calcified tissue covering the dentine of the root. It provides attachment for the *Sharpey's fibers* of the periodontal ligament, anchoring the tooth to the alveolar bone. |
| **Pulp** | Housed within the pulp cavity inside the dentine. Consists of loose connective tissue, fibroblasts, macrophages, blood vessels, and nerves. Communicates with the body via the *apical foramen*. |

### Embryological Development
Teeth develop from a combination of ectodermal and mesodermal (neural crest) tissues:
*   **Dental Lamina:** An epithelial thickening that gives rise to the **enamel organ**.
*   **Ameloblasts:** Ectoderm-derived cells that form the enamel. Once a tooth erupts, ameloblasts are lost, meaning enamel cannot regenerate.
*   **Odontoblasts:** Mesoderm-derived cells that form the dentine. They line the pulp cavity and can continue to form dentine throughout life.
*   **Pulp & Cementum:** Derived from the underlying mesenchyme. 

### Timeline of Permanent Tooth Eruption

| Tooth Type | Approximate Age of Eruption |
| :--- | :--- |
| First Molar | 6–7 years |
| Central Incisor | 7–8 years |
| Lateral Incisor | 8–9 years |
| First Premolar | 10–11 years |
| Second Premolar | 11–12 years |
| Canine | 12–13 years |
| Second Molar | 13–14 years |
| Third Molar (Wisdom tooth) | 17–25 years |

> **Mnemonic for Permanent Eruption Sequence:**
> **M**ama **I**s **I**n **P**ain, **P**apa **C**an **M**ake **M**edicine! 
> *(**M**olar 1, **I**ncisor 1, **I**ncisor 2, **P**remolar 1, **P**remolar 2, **C**anine, **M**olar 2, **M**olar 3)*

### Neurovascular Supply
Teeth and their associated gums possess a rich neurovascular supply, primarily derived from branches of the maxillary artery and the trigeminal nerve.

| Region | Sensory Nerve Supply | Arterial Supply |
| :--- | :--- | :--- |
| **Upper Teeth** | Posterior, Middle, and Anterior Superior Alveolar nerves (Branches of the [[Maxillary nerve]]) | Posterior and Anterior Superior Alveolar arteries (Branches of Maxillary artery) |
| **Lower Teeth** | Inferior Alveolar nerve (Branch of the Mandibular nerve) | Inferior Alveolar artery (Branch of Maxillary artery) |

### Clinical Anatomy
*   **Dental Caries (Tooth Decay):** Breakdown of the tooth enamel and dentine due to poor oral hygiene. If the decay reaches the pulp cavity, it causes severe pain due to the irritation of sensory nerve endings.
*   **Medicolegal Importance:** Because enamel is highly stable chemically and the hardest tissue in the body, teeth are selectively preserved after death. They are crucial for forensic identification and age estimation.
*   **Hutchinson's Teeth:** In congenital syphilis, the permanent upper central incisors are widely spaced and notched (the notch corresponds to a large segment of a small circle). In contrast, rickets causes a broader notch (small segment of a large circle).
*   **Impacted Wisdom Teeth:** The third molars often lack sufficient space to erupt normally, leading to impaction and enormous pain, frequently requiring surgical extraction.
*   **Eye Teeth Infection:** The upper canines are termed "eye teeth" because their extremely long roots extend up toward the medial angle of the eye. Infections here can spread via the facial vein and lead to fatal thrombosis of the [[Cavernous sinus]].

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
