---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 368
---


# Giant Cell Arteritis (Temporal Arteritis)

## Definition
Giant cell arteritis (also known as [[Giant Cell Arteritis|temporal arteritis]]) is a form of [[granulomatous inflammation]] that primarily affects medium-sized and large arteries. It most commonly involves the cranial arteries, particularly the temporal artery.

## Epidemiology
* **Age:** It predominantly affects elderly individuals, typically patients over the age of 70 years.
* **Sex:** There is a slight female preponderance.

## Etiology and Pathogenesis
* The exact cause remains unknown, but evidence points toward a T cell-mediated immunologic reaction directed against components of the arterial wall.
* The immune response is specifically targeted against the damaged internal elastic lamina.

## Sites of Involvement
* **Most common:** The disease preferentially affects the temporal artery, ophthalmic artery, and vertebral artery.
* **Other major arteries:** It can also involve the aorta (referred to as giant cell aortitis), as well as the common carotid artery, axillary artery, brachial artery, femoral artery, and mesenteric artery.

## Clinical Features
* **Headache:** Patients typically present with severe headaches, often localized along the course of the superficial temporal artery.
* **Jaw claudication:** Patients frequently experience pain in the jaw during chewing.
* **Visual symptoms:** Involvement of the ophthalmic artery is a medical emergency, as it can lead to sudden and permanent [[blindness]].
* **Systemic association:** The disease is strongly associated with polymyalgia rheumatica, a condition characterized by muscle pain and stiffness.

*Mnemonic for Clinical Features:* **"JAWS"**
* **J**aw claudication.
* **A**rteritis (headache and tender temporal artery).
* **W**eakness/stiffness in proximal muscles (polymyalgia rheumatica).
* **S**ight loss (due to ophthalmic artery occlusion).

## Morphologic and Microscopic Features
> [!warning] Diagram Alert
> Microscopic cross-section of an artery showing granulomatous inflammation, multinucleated giant cells, fragmented internal elastic lamina, and intimal thickening

* **Granulomatous inflammation:** The arterial wall shows a severe transmural granulomatous inflammatory infiltrate.
* **Giant cells:** There is a notable presence of multinucleated giant cells, which can be of the foreign body giant cell type or Langhans giant cell type.
* **Elastic lamina damage:** A characteristic feature is the fragmentation and destruction of the internal elastic lamina.
* **Luminal narrowing:** Eccentric or concentric intimal cellular proliferation occurs, which narrows the vessel lumen and can cause distal tissue ischaemia.

## Diagnosis and Management
* **Gold Standard:** A temporal artery biopsy is required to establish the diagnosis and confirm the presence of vascular lesions.
* **Symptom Relief:** Biopsy of the affected artery is not only of diagnostic value but it also occasionally relieves the patient of painful symptoms.
* **Treatment Importance:** Prompt diagnosis and treatment are crucial to prevent irreversible complications such as blindness.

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
