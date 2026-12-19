---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 476
---

# Splenic Infarcts

**Definition and Pathophysiology**
A [[Spleenic artery aneurysm, infarct and rupture#Splenic Infarct|splenic infarct]] occurs due to the occlusion of the splenic artery or its branches, leading to localized ischaemia and subsequent tissue death. Because the [[spleen]] is a solid organ with an end-arterial circulation (lacking significant dual blood supply or collateral anastomoses), the resulting lesion is characteristically a pale infarct (also known as an anaemic infarct). 

**Etiology**
The occlusion of the splenic vasculature can arise from macrovascular emboli or microvascular obstruction:

1. **Cardiac Thromboemboli (Most Common Cause):**
   * Emboli originating from the left side of the heart.
   * Mural thrombi in the left atrium (e.g., due to [[atrial fibrillation]]).
   * Mural thrombi in the left ventricle (e.g., following a [[Myocardial Infarction)|myocardial infarction]]).
   * Dislodged vegetations from [[infective endocarditis]] or vegetative endocarditis.
2. **Obstruction of Microcirculation:**
   * **Sickle cell anaemia:** Repeated microvascular occlusions lead to multiple splenic infarcts, eventually causing fibrotic shrinkage known as autosplenectomy. 
   * **Myeloproliferative diseases:** Such as chronic myeloid leukaemia (CML) or polycythaemia vera, where a massively enlarged spleen or hyperviscosity leads to impaired blood flow.
   * **[[Vasculitis]]:** Such as [[polyarteritis nodosa]] or other forms of arteritis.
   * **Malignancies:** e.g., Hodgkin's disease.
   * **Severe Systemic Infections:** Disseminated bacterial infections.

*Mnemonic for Causes of Splenic Infarction: **SPLEEN***
* **S**ickle cell anaemia 
* **P**olyarteritis nodosa (and other vasculitides)
* **L**eft heart thrombi (mural thrombi, atrial fibrillation)
* **E**ndocarditis (vegetations)
* **E**nlarged spleen (myeloproliferative disorders)
* **N**eoplasms ([[Lymphoma|lymphomas]])

---

#### Morphology of Splenic Infarcts

> [!warning] Diagram Alert
> Gross and microscopic appearance of a wedge-shaped pale infarct in the spleen, showing the occluded vessel at the apex and the capsular base

**Macroscopic (Gross) Features**
* **Number:** Often multiple.
* **Color:** Typically pale, white, or yellowish-white (anaemic infarct). In the very early stages (first 2-3 days), it may appear slightly red or congested before becoming distinctly pale.
* **Shape:** Characteristically wedge-shaped infarct.
* **Orientation:** The **base** of the wedge rests at the periphery (under the splenic capsule), and the **apex** points towards the splenic hilum (where the occluded vessel is located).
* **Capsule:** The overlying capsule often shows a fibrinous exudate (fibrinous pleuritis/peritonitis analogue), which can cause localized pain.
* **Late stage:** Over time, the necrotic tissue shrinks and is replaced by a depressed, firm fibrous scar.

**Microscopic Features**
* **Core Lesion:** Shows hallmark features of coagulative necrosis. The basic tissue architecture is preserved as "ghost outlines" of cells, but there is a complete loss of nuclei and cytoplasmic detail.
* **Margins:** The periphery of the infarct demonstrates an active inflammatory reaction. 
  * *Early phase:* Infiltration by [[Leukocyte Classification#Neutrophils|neutrophils]] and hyperaemia.
  * *Late phase:* Infiltration by [[macrophages]] to clear cellular debris, followed by proliferation of [[Scleroderma|fibroblasts]] and granulation tissue.
* **Resolution:** The area of [[Tissue Necrosis|necrosis]] is progressively replaced by dense collagenous tissue, forming a fibrous scar.

---

#### Clinical Features and Complications

| Feature | Description |
| :--- | :--- |
| **Symptomatology** | Can be asymptomatic. When symptomatic, it classically presents as acute left upper quadrant pain or referred pain to the left shoulder. |
| **Physical Examination** | [[Spleenomegaly and Hypersplenism#Splenomegaly\|Splenomegaly]] may be present (especially if due to underlying myeloproliferative diseases or leukaemia). Friction rub may be heard over the spleen due to capsular inflammation. |
| **Prognosis** | Generally not lethal on its own, but depends heavily on the underlying pathology (e.g., severe [[Infective Endocarditis\|endocarditis]] or sickle cell crisis). |
| **Complications** | [[Spleenic artery aneurysm, infarct and rupture#Splenic Rupture\|Splenic rupture]] (rare but life-threatening), abscess formation (if the embolus was septic, turning a bland infarct into a septic infarct), and autosplenectomy (in sickle cell disease). |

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
