---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1039
---


# Global Cerebral Hypoxia / Global Hypoxic-Ischaemic Encephalopathy

Global Cerebral Hypoxia (also referred to as Global Hypoxic-Ischaemic Encephalopathy or Global Cerebral Ischemia) is a condition resulting from a severe, generalized reduction in blood flow or oxygen deprivation to the entire neural tissue. 

The brain relies heavily on a continuous supply of oxygen and [[glucose]] for aerobic metabolism via the [[citric acid cycle]]. While it represents a small fraction of total body weight, the brain receives approximately 20% of the total [[cardiac output]]. Neural tissue has extremely limited energy reserves; consequently, complete deprivation of oxygen and blood flow for more than 3 to 4 minutes leads to irreversible [[Tissue Necrosis|necrosis]] of neurons and [[neuroglial cells]].

### Etiology and Mechanisms of [[Hypoxia|Anoxia]]
Deprivation of oxygen to the brain can occur via four primary mechanisms:

> **Mnemonic:** **A**lways **A**void **H**armful **S**ituations
> *   **A**noxic
> *   **A**naemic
> *   **H**istotoxic
> *   **S**tagnant

*   **Anoxic Anoxia:** Caused by low inspired pO2.
*   **Anaemic Anoxia:** Caused by a reduction in oxygen-carrying haemoglobin (e.g., severe [[Definition and Classification of Anemia|anemia]], carbon monoxide intoxication).
*   **Histotoxic Anoxia:** Caused by direct toxic injury to cellular respiratory enzymes (e.g., [[cyanide poisoning]]).
*   **Stagnant Anoxia (Ischaemic Anoxia):** Caused by a cessation or severe drop in blood flow, leading to hypoxia and local accumulation of toxic metabolites. Major triggers include [[cardiogenic shock]], [[cardiac arrest]], and widespread [[atherosclerosis]]. 
*   *Note:* Repeated episodes of severe [[Hypoglycemia in neonate|hypoglycemia]] (such as those caused by an [[insulinoma]]) can mimic the neurological damage seen in global ischemia because neurons are completely dependent on serum glucose.

### Pathophysiology & Survival Factors
In normal individuals, an auto-regulatory vascular control mechanism adequately perfuses the brain down to a systolic arterial pressure of 50 mmHg. A drop below this critical threshold causes a rapid fall in cerebral perfusion pressure, culminating in ischaemic encephalopathy. 

The maximum time the Central Nervous System can survive irreversible ischaemic damage depends on four critical factors:
1. Severity of the hypoxic episode.
2. Presence of pre-existing cerebrovascular disease.
3. Age of the patient.
4. Body temperature.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of global cerebral hypoxia starting from drop in systolic pressure to rapid fall in cerebral perfusion pressure and subsequent encephalopathy

### Clinical Features and Consequences
The clinical presentation is directly correlated with the duration and magnitude of the ischemic insult:

| Severity of Ischemia | Clinical Consequence & Pathology |
| :--- | :--- |
| **Mild Global Ischemia** | Results in transient confusion with a prompt and complete recovery. |
| **Moderate Global Ischemia** | Leads to **watershed infarcts**, which are zones of infarction occurring in the vulnerable areas lying between the vascular territories of major cerebral arteries. |
| **Severe Global Ischemia** | Results in diffuse necrosis of brain tissue. If the patient survives the initial insult, it often leads to a post-ischaemic confusional state, [[coma]], a persistent vegetative state, or total brain death. |

### Morphologic and Pathologic Features

**Microscopic Changes:**
*   **Selective Vulnerability:** Neurons are much more susceptible to hypoxic injury than glial cells. Specifically, the Purkinje cells of the cerebellum and the pyramidal cells of the cerebral cortex are extremely prone to ischemic damage.
*   **Laminar Necrosis:** In the cerebral cortex, the ischemic loss of the pyramidal cell layer is notably more severe than that of the granular cell layer, producing a characteristic microscopic pattern known as laminar necrosis. 
*   **Cellular Appearance:** Affected neurons display intensely eosinophilic cytoplasm (red neurons) with small, pyknotic nuclei.

**Long-Term Changes and Resolution:**
*   **Liquefactive Necrosis:** Unlike most other solid organs that undergo coagulative necrosis, hypoxic cell death within the Central Nervous System distinctively manifests as liquefactive necrosis. Proteolytic enzymes released primarily from microglial cells digest and liquefy the dead parenchymal tissue.
*   **Fibrillary Gliosis:** Over time, the dead and dying nerve cells disappear and the defect is filled by proliferating astrocytes, a reparative process known as reactive fibrillary gliosis.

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
