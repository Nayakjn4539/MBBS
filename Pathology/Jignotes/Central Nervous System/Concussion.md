---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1032
---


# Central Nervous System Trauma: Parenchymal Brain Damage and Concussion

### Overview of Central Nervous System Trauma
*   **Etiology:** Motor vehicle accidents, accidental falls, and violence are the most important causes of traumatic injuries to the central nervous system.
*   **Major Consequences:** Mechanical trauma to the central nervous system can lead to three main consequences, which may occur in isolation or combination:
    1.  Parenchymal Brain Damage (which includes concussion, contusions, and [[lacerations]])
    2.  Epidural Haematoma
    3.  [[Concussion#Subdural Haematoma|Subdural Haematoma]]

> [!warning] Diagram Alert
> Flowchart illustrating the classification of CNS trauma consequences including parenchymal damage and haematomas

### Forms of Parenchymal Brain Damage
Trauma to the central nervous system directly affects the brain substance, leading to various morphological forms of parenchymal damage. 

#### 1. Concussion
*   **Definition & Gross Morphology:** In milder forms of traumatic brain injury such as concussion, the macroscopic (gross) changes are often minimal. When changes are present, they may only manifest as small, multiple haemorrhages within the brain tissue. 

#### 2. Contusions and Lacerations
*   **Definition:** These lesions represent direct damage to the brain parenchyma, particularly affecting the cerebral hemispheres.
*   **Etiology:** Most often the result of blunt trauma. The overlying skull may or may not be fractured.
*   **Associated Findings:** They are invariably accompanied by traumatic subarachnoid haemorrhage.
*   **Microscopic Features:**
    *   *Acute Phase:* The affected brain parenchyma at the site of impact is haemorrhagic, necrotic, and fragmented.
    *   *Healed Phase:* On healing, these lesions appear as shrunken, depressed areas. They are characterized by the presence of golden-brown haemosiderin pigment on the surface.

#### 3. Traumatic Intracerebral Haemorrhage
*   **Pathogenesis:** Mechanical trauma to the central nervous system can cause the parenchymal blood vessels of the hemispheres to tear, resulting in multiple intracerebral haemorrhages.

#### 4. Brain Swelling
*   **Features:** Head injuries may be accompanied by secondary brain swelling, which can either be localized to the site of the impact or present as diffuse swelling.

### Associated Extra-Parenchymal Consequences
Often, parenchymal damage such as a concussion or contusion is accompanied by bleeding into the meningeal spaces.

#### Epidural Haematoma
*   **Pathogenesis:** Accumulation of arterial blood between the dura mater and the skull.
*   **Cause:** Classically due to a skull fracture (especially of the temporal bone) leading to rupture of the middle meningeal artery.
*   **Clinical Features:** May present with a "lucid interval" before progressive loss of consciousness and neurologic signs develop. The rapidly accumulating arterial blood expands, compresses the dura mater, and flattens the underlying gyri.
*   **Radiology:** Appears as a lens-shaped (biconvex) lesion on a CT scan.
*   **Complications:** Lethal brain herniation can occur if the haematoma is not drained early.

#### Subdural Haematoma
*   **Pathogenesis:** Collection of venous blood underneath the dura mater, which covers the surface of the brain.
*   **Cause:** Due to the tearing of the bridging veins that lie between the dura mater and the arachnoid mater, usually arising with trauma.
*   **Types:**
    *   *Acute:* Arises rapidly due to severe trauma, caused by tearing of communicating veins.
    *   *Chronic:* Has an increased rate of occurrence in the elderly due to age-related cerebral atrophy, which stretches the bridging veins and makes them prone to tearing. It is composed of liquid blood separated from the underlying brain by a membrane composed of granulation tissue.
*   **Radiology:** Appears as a crescent-shaped lesion on a CT scan.
*   **Clinical Features:** Presents with progressive neurologic signs. Lethal brain herniation is a major complication.

### Easy-to-Remember Mnemonics
**"E-M-L" & "S-B-C"** (For differentiating major traumatic haematomas)
*   **E**pidural = **M**iddle meningeal artery = **L**ens shaped
*   **S**ubdural = **B**ridging veins = **C**rescent shaped

### Clinicopathological Correlation 

| Type of Traumatic Lesion | Injured Vessel | Gross / Radiological Appearance | Key Clinical / Morphological Features |
| :--- | :--- | :--- | :--- |
| **Concussion** | Microvasculature | Minimal to small multiple haemorrhages | Mild form of Parenchymal Brain Damage |
| **Contusions / Lacerations** | Parenchymal vessels | Haemorrhagic, necrotic, fragmented tissue | Heals with golden-brown haemosiderin pigment |
| **Epidural Haematoma** | Middle meningeal artery | Lens-shaped (Biconvex) on CT | Associated with skull fracture, lucid interval, rapid arterial expansion |
| **Subdural Haematoma** | Bridging veins | Crescent-shaped on CT | Covers brain surface; common in elderly with cerebral atrophy |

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
