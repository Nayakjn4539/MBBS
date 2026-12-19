---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1044
---

# Subdural Empyema

**Definition**
A subdural empyema is a severe, suppurative inflammatory lesion of the central nervous system. It is characterized by the accumulation of pus or infected exudate within the potential space between the dura mater and the arachnoid mater (the subdural space).

> [!warning] Diagram Alert
> anatomy of the cranial meninges showing the accumulation of pus in the subdural space between the dura mater and arachnoid mater

#### Etiopathogenesis and Routes of Infection
Inflammatory lesions of the central nervous system, including subdural empyema, typically arise when infectious organisms breach the protective barriers of the brain. The spread of infection occurs through the following primary routes:

*   **Local Extension (Contiguous Spread):** This is a highly common route where infection extends directly from an adjacent, localized focus. Classic primary sources include [[otitis media]] (middle ear infection) and paranasal sinus infections such as frontal sinusitis or mastoid sinusitis.
*   **Direct Implantation:** Pathogens can be directly introduced into the subdural space following traumatic [[Skull Fractures]] or through surgical/congenital defects in the bony and meningeal coverings of the [[Examination of the Newborn#Nervous System|nervous system]].
*   **Hematogenous Spread:** Microorganisms can reach the nervous system via the bloodstream from a distant infectious source in the body.

> **Mnemonic for Routes of Spread in CNS Infections:**
> **LSD**
> **L**ocal extension (Sinusitis, otitis media)
> **S**kull fractures (Direct implantation)
> **D**issemination (Hematogenous spread via blood)

---

*Note: The provided sources briefly list subdural empyema and its primary routes of infection. To provide a comprehensive, exam-ready medical note, the following morphological and clinical details are drawn from external expert pathology knowledge and are not present in the provided sources.*

#### Morphological Features (External Knowledge)
*   **Gross Pathology:** 
    *   A thick, purulent exudate accumulates over the convexities of the cerebral hemisphere within the subdural space.
    *   The collection of pus can exert significant mass effect, leading to the flattening of the underlying cerebral gyri and compression of the brain parenchyma.
*   **Microscopic Pathology:** 
    *   The exudate is densely cellular, predominantly composed of polymorphonuclear neutrophils mixed with necrotic cellular debris and fibrin.
    *   Over time, the inner surface of the dura mater develops a layer of organizing granulation tissue accompanied by chronic inflammatory cells, which attempts to wall off the infection.

#### Clinical Features and Complications (External Knowledge)
*   **Clinical Presentation:** Patients typically present with a triad of fever, progressive headache, and focal neurologic deficits. Rapid clinical deterioration, including neck stiffness (meningismus), seizures, and altered sensorium, is common due to the mass effect and intense local inflammation.
*   **Complications:**
    *   **Venous Infarction:** The intense inflammation frequently spreads to the bridging veins that cross the subdural space, causing [[thrombophlebitis]]. This can lead to venous occlusion and secondary cerebral infarction.
    *   **Brain Abscess or Meningitis:** The infection can cross the arachnoid mater to cause purulent meningitis or extend deeper into the brain tissue, forming a [[brain abscess]].
    *   **Herniation:** Severe swelling and mass effect can cause fatal brain herniation.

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
