---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1033
---

# Direct Parenchymal Injury

### Direct Parenchymal Injury of the Central Nervous System

**1. Overview and Etiology**
Direct parenchymal injury refers to the physical damage sustained by the brain parenchyma following trauma to the Central Nervous System (CNS). 
*   **Common Causes**: Major etiologies of [[traumatic brain injury]] include motor vehicle accidents, accidental falls, and physical violence. 
*   These traumatic injuries to the CNS can occur in isolation or in combination with other meningeal or vascular traumas.

**2. Forms of Parenchymal Brain Damage**
*Mnemonic to remember the major forms of direct parenchymal injury:* **CLIPS**
*   **C**ontusions
*   **L**acerations
*   **I**ntracerebral haemorrhage
*   **P**arenchymal **S**welling

#### A. Contusions and [[Lacerations]]
These are the most common presentations of direct parenchymal damage and behave similarly to soft tissue injuries elsewhere in the body.
*   **Pathogenesis**: Result from direct blunt force transferring kinetic energy to the brain parenchyma, particularly affecting the cerebral hemispheres.
*   **Associated Features**: 
    *   **Skull Status**: The overlying skull may or may not exhibit a skull fracture.
    *   **Bleeding**: They are almost invariably accompanied by a traumatic subarachnoid haemorrhage.
*   **Morphology**:
    *   *Gross Features*: The structural changes can range from minimal disruptions to small, multiple haemorrhages across the affected area.
    *   *Microscopic Features*: The brain parenchyma at the site of impact is distinctly haemorrhagic, necrotic, and fragmented.
    *   *Healing Stage*: As the lesions undergo organization and healing, they appear as shrunken, depressed areas on the cortical surface. A characteristic feature of an old, healed contusion is the presence of golden-brown haemosiderin pigment resulting from macrophage breakdown of blood.

#### B. Traumatic Intracerebral Haemorrhage
*   **Pathogenesis**: Severe physical trauma to the CNS exerts shearing and tearing forces on the delicate parenchymal vessels within the cerebral hemispheres.
*   **Consequence**: This vascular tearing leads to the extravasation of blood directly into the brain tissue, creating multiple intracerebral haemorrhages. 

#### C. Brain Swelling (Cerebral Oedema)
*   **Overview**: Mechanical head injury is frequently accompanied by varying degrees of brain swelling.
*   **Distribution**: The swelling may present as a localized oedema directly surrounding the contused area, or it can manifest as a dangerous diffuse brain swelling increasing the overall intracranial pressure.

> [!warning] Diagram Alert
> Illustration comparing a normal brain slice to one showing the different forms of parenchymal injury: a wedge-shaped cerebral contusion with localized haemorrhage, a laceration showing physical tissue tearing, and generalized brain swelling with narrowed sulci and flattened gyri

**3. Summary of Direct Parenchymal Injuries**

| Type of Injury | Primary Mechanism | Key Morphologic & Clinical Features |
| :--- | :--- | :--- |
| **Contusions & Lacerations** | Blunt trauma causing impact against the skull | Fragmented, necrotic parenchyma; heals with golden-brown haemosiderin pigment; associated with subarachnoid haemorrhage. |
| **Intracerebral Haemorrhage** | Tearing of parenchymal vessels | Pools of blood directly within the cerebral hemispheres. |
| **Brain Swelling** | Trauma-induced vascular permeability or cellular injury | Localized or diffuse volume expansion of the brain tissue. |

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
