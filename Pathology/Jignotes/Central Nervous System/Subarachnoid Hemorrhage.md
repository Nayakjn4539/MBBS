---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1041
---

# Subarachnoid Hemorrhage

**Definition**  
A Subarachnoid Hemorrhage (SAH) refers to bleeding into the subarachnoid space, the anatomic compartment located between the arachnoid mater and the pia mater covering the brain and spinal cord. 

#### Etiology and Pathogenesis
The most common causes of non-traumatic Subarachnoid Hemorrhage include:
1. **Ruptured Berry Aneurysm**: Accounts for approximately 85% of all cases.
2. **Arteriovenous (AV) Malformations**: Abnormal tangles of blood vessels prone to rupture.
3. **Bleeding Diathesis/Anticoagulated State**: Systemic conditions or medications that impair normal coagulation. 

> [!warning] Diagram Alert
> Illustration showing the anatomical layers of the meninges (dura, arachnoid, pia) with blood pooling specifically within the subarachnoid space

#### Berry Aneurysms (Saccular Aneurysms)
Because Berry aneurysms are the primary culprit behind SAH, understanding their pathology is highly testable:
*   **Pathology**: These are thin-walled, saccular outpouchings of cerebral arteries. They develop over time due to a developmental defect in the tunica media (the muscular layer) of the arterial wall, making them susceptible to bulging and eventual rupture. 
*   **Location**: They most frequently occur in the anterior circulation of the [[Circle of Willis]], specifically at vascular branch points. The most common site is the branching of the anterior communicating artery.
*   **Systemic Associations**: There is a well-documented increased incidence of Berry aneurysms in patients with:
    *   [[Autosomal dominant polycystic kidney disease]] (ADPKD).
    *   [[Marfan syndrome]].
    *   Coarctation of the aorta.

> **Mnemonic for Berry Aneurysm Associations:**
> Think **"Berrys MAP"**:
> **M** = Marfan syndrome
> **A** = Autosomal dominant polycystic kidney disease (ADPKD)
> **P** = Point of branching (Most common site) / [[Polycystic kidney disease]]

#### Clinical Presentation
The presentation of SAH is striking, acute, and considered a critical medical emergency.
*   **"Worst Headache of My Life"**: Patients typically describe a severe, bursting headache of sudden onset, usually in the occipital region.
*   **Meningeal Signs**: Nuchal rigidity (stiff neck) is classic due to blood irritating the meninges.
*   **Neurologic Deficits**: May be followed by loss of consciousness, nausea, and vomiting.

#### Cerebrospinal Fluid (CSF) Analysis
A [[lumbar puncture]] is crucial for diagnosing SAH, especially if a CT scan is unavailable or equivocal. The fluid must be carefully analyzed to differentiate a true SAH from a traumatic lumbar puncture (a "traumatic tap" caused by needle injury to the venous plexus during the procedure).

**Key Finding: Xanthochromia**  
Xanthochromia refers to the pink or yellow discoloration of the CSF supernatant following centrifugation. In SAH, red blood cells hemolyze and release oxyhemoglobin, which is subsequently converted into [[bilirubin]] by [[macrophages]] in the leptomeninges. This yellow xanthochromia reliably develops about 12 hours after the initial bleeding episode.

| CSF Finding | Traumatic Lumbar Puncture | Subarachnoid Hemorrhage |
| :--- | :--- | :--- |
| **Gross Appearance** | Blood is more concentrated in initial tubes and clears in later tubes; blood clots on standing. | Blood is uniform in all tubes; blood does not clot on standing. |
| **Supernatant (within 1 hr)** | Clear. | Pink or yellow (xanthochromia). |
| **Microscopy** | Progressive decrease of red cells in later tubes; red cell clumps. | Uniform red cell counts in all tubes; presence of hemosiderin-laden macrophages. |
| **D-dimer Test** | Negative. | Positive. |
| **CSF Pressure** | Normal. | Increased. |
| **CSF Protein** | Normal. | Increased. |

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step differentiation between a traumatic tap and a true subarachnoid hemorrhage based on the sequential 3-tube CSF collection method

#### Complications
*   **Cerebral Infarction**: The presence of blood in the subarachnoid space can induce intense vasospasm in the cerebral arteries, leading to downstream ischemic cerebral infarction.
*   **Intracerebral Hematoma**: If the ruptured aneurysm bleeds heavily, blood may track directly into the brain parenchyma.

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
