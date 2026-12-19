---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1040
---

# Intraparenchymal Hemorrhage

### Intraparenchymal Hemorrhage (Intracerebral Hemorrhage)

Intraparenchymal hemorrhage, also known as intracerebral hemorrhage, is defined as spontaneous bleeding directly into the brain parenchyma. It is a major cause of neurologic morbidity and mortality, often manifesting as a devastating stroke syndrome. 

#### Etiology and Pathogenesis
The underlying pathogenesis is strongly linked to long-standing vascular changes in the brain.
*   **Primary Cause:** The condition is classically a complication of chronic [[systemic hypertension]]. 
*   **Vascular Alterations:** Most middle-aged or elderly hypertensive patients develop microaneurysms in the very small cerebral arteries within the brain tissue. 
*   **Rupture:** These specific vascular lesions, known as Charcot-Bouchard microaneurysms, are highly susceptible to rupture.
*   **Target Vessels:** The lenticulostriate vessels are classically involved, leading to massive extravasation of blood into the surrounding brain tissue.

> [!warning] Diagram Alert
> anatomical cross-section of the brain illustrating the basal ganglia, putamen, and internal capsule, highlighting the lenticulostriate vessels and a typical intraparenchymal hematoma

#### Common Anatomical Sites
The bleeding does not occur randomly; it favors specific deep brain structures.
1.  **[[Basal ganglia]]** (Most common site, specifically the [[putamen]] and the internal capsule).
2.  **Pons**.
3.  **Cerebellar cortex**.

> **Mnemonic:** To remember the most common sites of hypertensive intraparenchymal hemorrhage, use **BPC** (**B**lood **P**ours **C**entrally):
> *   **B** = Basal ganglia
> *   **P** = Pons
> *   **C** = Cerebellar cortex

#### Clinical Features
The clinical onset is typically dramatic and escalates quickly.
*   **Acute Symptoms:** Presents with sudden and severe headache, nausea, and vomiting.
*   **Neurologic Deficits:** Rapid development of focal neurologic deficits corresponding to the affected area (presenting as hemispheric signs, brainstem signs, or cerebellar signs).
*   **Consciousness:** Patients quickly experience loss of consciousness, which eventually progresses to [[coma]].
*   **Mortality:** The condition is highly lethal; approximately 40% of patients die within the first 3 to 4 days. Death is frequently caused by the catastrophic extension of the [[haemorrhage]] into the ventricles.

#### Morphologic Features
The pathology can be divided into acute changes and chronic resolution phases.

| Feature Type | Pathological Description |
| :--- | :--- |
| **Gross Pathology** | Appears as a dark mass of clotted blood replacing the normal brain parenchyma. The borders are sharply defined and show a narrow rim of partially necrotic parenchyma. |
| **Ventricular Involvement** | The ipsilateral ventricles become distorted and compressed due to mass effect. They may also contain blood in their lumina if the [[haematoma]] dissects inward. |
| **Microscopic Pathology** | Small ring haemorrhages are characteristically seen in the Virchow-Robin space along the border zone of the primary bleed. |
| **Chronic Resolution (Late Stage)** | Over weeks to months, the haematoma is gradually cleared, leaving behind an apoplectic cyst. This cystic space is associated with permanent loss of function. |

*Note: Rarely, the massive pressure and volume of blood may rupture through the surface of the brain directly into the subarachnoid space.*

#### Prevention and Management Focus
*   Because the condition is fundamentally tied to elevated blood pressure, proactive treatment of hypertension reduces the incidence of intracerebral hemorrhage by exactly half.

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
