---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1042
---

# Vascular Dementia

### **Overview & Epidemiology**
Vascular dementia is a major neurocognitive disorder characterized by the progressive decline in cognitive function due to cerebrovascular compromise. 
*   **Prevalence:** It is the 2nd most common cause of [[Vascular Dementia|dementia]] overall. 
*   **Basic Principle:** Like other dementias, it ultimately involves the degeneration of the cortex and the loss of neurons within the gray matter, which clinically manifests as dementia.

### **Etiology & Pathogenesis**
The fundamental mechanism of vascular dementia is the development of multi focal infarction and localized tissue injury throughout the brain. Because neurons are entirely dependent on serum glucose and oxygen, they are highly susceptible to [[Acute Limb ischemia|ischemia]] and undergo [[Tissue Necrosis\|necrosis]] rapidly when blood supply is compromised. 

The primary underlying vascular pathologies responsible for these infarcts include:
1.  **[[Cardiovascular Diseases|Hypertension]]**
2.  **[[Atherosclerosis]]**
3.  **[[Vasculitis]]**

*Mnemonic to remember the major causes of Vascular Dementia:* 
**HAV** a stroke of bad memory!
*   **H**ypertension
*   **A**therosclerosis
*   **V**asculitis

### **Mechanisms of Vascular Injury**
The structural damage to the central nervous system in vascular dementia is directly tied to the vascular occlusions or injuries that deprive the brain parenchyma of necessary perfusion.

| Pathological Process | Mechanism & Result |
| :--- | :--- |
| **Hypertension** | Chronic elevated systemic pressure damages cerebral vessels, predisposing to occlusions or hemorrhages that cause focal neurological deficits and ischemic injury. |
| **Atherosclerosis** | Stenosing plaques form in the cerebral arteries, leading to local vascular occlusion or serving as a source for emboli, ultimately resulting in cerebral infarction. |
| **Vasculitis** | Inflammatory destruction of the blood vessel walls compromises luminal blood flow, creating scattered ischemic zones and multi focal infarction. |

> [!warning] Diagram Alert
> A flowchart illustrating the pathogenesis of vascular dementia: starting from vascular risk factors (Hypertension, Atherosclerosis, Vasculitis) leading to multifocal cerebral infarction, culminating in cortical degeneration and cognitive decline

### **Associated Pathological Changes**
While the gross and microscopic changes depend heavily on the specific vessels occluded, the hallmark of vascular dementia is the cumulative burden of multi focal infarction. 
*   **Infarction Evolution:** A focal area of cerebral infarction initially presents with eosinophilic neuronal necrosis (red neurons). 
*   **Liquefactive Necrosis:** Unlike most solid organs, hypoxic death of cells within the central nervous system manifests as liquefactive necrosis. 
*   **Late Stage:** Over weeks to months, [[macrophages]] clear the necrotic debris, and the infarcted areas are replaced by fluid-filled cystic spaces surrounded by reactive astrocytosis (gliosis). The accumulation of these multifocal cystic lesions and the corresponding loss of cortical tissue directly drive the clinical symptoms of dementia.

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
