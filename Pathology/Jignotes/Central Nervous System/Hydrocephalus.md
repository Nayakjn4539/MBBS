---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1025
---

# Hydrocephalus

Hydrocephalus is a pathological condition characterized by the abnormal accumulation of [[cerebrospinal fluid]] (CSF) within the ventricular system of the brain, leading to the enlargement of the cerebral ventricles. It can occur as a primary developmental anomaly or as a secondary complication to other central nervous system diseases. 

> [!warning] Diagram Alert
> Flowchart depicting the normal circulation of cerebrospinal fluid and the exact anatomical points of obstruction leading to different types of hydrocephalus

#### Classification and Pathogenesis

Hydrocephalus is broadly classified based on the mechanism of CSF flow impairment into communicating and non-communicating (obstructive) types, along with specific clinical variants like normal pressure hydrocephalus.

**1. Communicating Hydrocephalus**
In this type, there is an enlargement of the ventricular system, but the cerebrospinal fluid flows freely between the dilated cerebral ventricles and the spinal canal. It occurs due to an imbalance between CSF production and absorption.
*   **Deficient Reabsorption of CSF:** This is the most common mechanism. It occurs when the arachnoid villi fail to reabsorb CSF adequately. Common causes include:
    *   Post-infectious states, such as after acute pyogenic meningitis or [[tuberculous meningitis]].
    *   Post-hemorrhagic states, such as following a [[subarachnoid hemorrhage]].
*   **Overproduction of CSF:** A much rarer cause, typically associated with tumors of the choroid plexus, such as a choroid plexus papilloma.

**2. Non-Communicating (Obstructive) Hydrocephalus**
This form results from a physical blockage that obstructs the flow of CSF within the ventricular system or at its outlets. 
*   **Neoplastic Causes:** Tumors adjacent to or within the ventricular system can compress the CSF pathways. Examples include:
    *   [[Ependymoma]] (most commonly arises in the fourth ventricle).
    *   Subependymoma (solid, sometimes calcified tumors that, if large, lead to hydrocephalus).
    *   [[Medulloblastoma]].
    *   Choroid plexus papilloma.
*   **Inflammatory/Infectious Causes:** 
    *   In acute pyogenic meningitis, purulent exudate can physically interfere with CSF flow, resulting in obstructive hydrocephalus.
    *   In late cases of tuberculous meningitis, dense fibrous adhesions develop in the subarachnoid space, causing mechanical obstruction.
    *   Cerebral abscess.
*   **Hemorrhagic Causes:** Parenchymal hemorrhage, intraventricular hemorrhage, [[epidural hematoma]], and [[subdural hematoma]] can cause mass effect and obstruction.

**3. Normal Pressure Hydrocephalus (NPH)**
Normal pressure hydrocephalus is a distinct clinical entity commonly seen in adults, presenting with increased CSF resulting in dilated ventricles without a corresponding dramatic increase in intracranial pressure.
*   **Etiology:** Usually idiopathic.
*   **Clinical Features:** NPH classically presents with a specific clinical triad. 
    > **Mnemonic:** **"Wet, wobbly, and wacky"**
    *   **Wet:** [[Urinary incontinence]].
    *   **Wobbly:** Gait instability.
    *   **Wacky:** Dementia.
*   **Management:** A therapeutic [[lumbar puncture]] (removing a volume of CSF) often transiently improves symptoms, aiding in diagnosis. The definitive treatment is the surgical placement of a ventriculoperitoneal shunt.

**4. Congenital Hydrocephalus**
This form is present at birth and is often associated with developmental defects or intrauterine infections.
*   **Associations:** It is a classic complication of [[congenital toxoplasmosis]] (infection by *[[Toxoplasma gondii]]*), which can also result in fetal death, microcephaly, and cerebral calcifications.

#### Common Causes of Hydrocephalus by Etiology

| Category | Specific Causes |
| :--- | :--- |
| **Infections** | Acute pyogenic meningitis, Tuberculous meningitis, Congenital toxoplasmosis |
| **Neoplasms** | Ependymoma, Subependymoma, Medulloblastoma, Choroid plexus papilloma |
| **Vascular Events** | Subarachnoid hemorrhage, Intraventricular hemorrhage, Epidural hematoma, Subdural hematoma |
| **Idiopathic** | Normal pressure hydrocephalus (in adults) |

#### Pathological Consequences and Complications
*   **Ventricular Dilation:** Accumulation of fluid causes progressive dilation of the ventricles, exerting pressure on surrounding brain parenchyma.
*   **Neurological Deficits:** In children and adults, it can lead to hearing loss, [[seizures]], and cognitive decline (dementia) secondary to prolonged pressure and fibrosis.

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
