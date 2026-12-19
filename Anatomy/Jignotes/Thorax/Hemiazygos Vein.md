---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 462
---

# Hemiazygos Vein

### Overview of the Hemiazygos Vein

The hemiazygos vein (also known as the inferior hemiazygos vein) is a major venous structure located in the [[posterior mediastinum]]. It represents the left-sided structural equivalent and mirror image of the lower portion of the [[azygos vein]]. Together with the azygos vein and the [[accessory hemiazygos vein]], it forms the azygos venous system, which plays a crucial role in draining deoxygenated blood from the [[thoracic wall]] and upper lumbar regions, while serving as a vital collateral pathway between the [[superior vena cava]] and [[inferior vena cava]].

### Formation and Origin

The origin of the hemiazygos vein is highly variable, but it typically arises in the abdominal cavity through one of the following mechanisms:

- **Venous Confluence**: Formed by the union of the left ascending lumbar vein and the left subcostal vein.
- **Renal Origin**: It frequently arises from or communicates with the posterior surface of the left renal vein via the lumbar azygos vein.

### Anatomical Course and Relations

The hemiazygos vein follows a distinct superior and then rightward transverse course:

1.  **Diaphragmatic Passage**: It exits the abdomen and enters the thoracic cavity by piercing the left crus of the diaphragm.
2.  **Ascent**: It ascends vertically on the left side of the vertebral column within the posterior mediastinum. During its ascent, it is characteristically overlapped anteriorly by the descending thoracic aorta.
3.  **Transverse Crossing**: At the vertebral level of **T8 or T9**, the vein makes an abrupt turn to the right.
4.  **Termination**: As it crosses the midline, it passes _posterior_ to the descending thoracic aorta, [[oesophagus]], and [[thoracic duct]] before terminating into the azygos vein.

> [!warning] Diagram Alert
> Course and tributaries of the hemiazygos vein showing its formation in the abdomen, ascent in the left posterior mediastinum, rightward crossing at T8/T9 behind the thoracic duct and aorta, and termination into the azygos vein

### Tributaries

The hemiazygos vein receives venous drainage from multiple structures in the lower left thorax:

| Category          | Specific Tributaries                                                       |
| :---------------- | :------------------------------------------------------------------------- |
| **Thoracic Wall** | The 9th, 10th, and 11th left posterior intercostal veins               |
| **Visceral**      | Oesophageal veins draining the mid-to-lower esophagus                  |
| **Mediastinal**   | Various small mediastinal veins draining surrounding connective tissue |

### Clinical and Applied Anatomy

- **Collateral Circulation**: The azygos venous system (including the hemiazygos) lacks valves and acts as a crucial collateral venous pathway. In conditions like inferior vena cava obstruction (e.g., from [[thrombosis]] or compression), this system dilates to return blood from the lower body to the [[right atrium]] via the superior vena cava.
- **Anatomical Variability**: The hemiazygos vein exhibits immense anatomical variation. Occasionally, it may be underdeveloped or entirely absent, in which case the left posterior intercostal veins may drain directly across the vertebral column into the azygos vein or upwards into an enlarged accessory hemiazygos vein.
- **Portosystemic Anastomoses**: It connects the caval venous system and the vertebral venous plexus, and via esophageal tributaries, it provides a functional portocaval link that becomes engorged (forming oesophageal varices) during [[portal hypertension]].

> **_Mnemonic_**
> To remember the vertebral level where the hemiazygos vein crosses the midline:
> **H**emiazygos crosses at **H** (H is the **8th** letter of the alphabet = **T8** level).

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
