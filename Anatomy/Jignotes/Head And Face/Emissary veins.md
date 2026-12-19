---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1075
---
# Emissary veins

### Emissary Veins: Overview and Characteristics

Emissary veins are crucial, valveless venous channels that traverse the cranial bones to connect the extracranial veins (such as those of the scalp and face) with the intracranial dural venous sinuses. 

*   **Function:** They act as a pressure-regulating mechanism. Because they are valveless, blood can flow bidirectionally to maintain constant intracranial pressure; if intracranial pressure increases, blood is shunted outwards, and under normal conditions, blood typically flows inwards. 
*   **Structural Significance:** Although they do not possess valves, their passage through the bony canals of the skull inherently limits their distension. The largest recognized emissary veins in the body are the superior ophthalmic veins.

### Major Emissary Veins and Their Connections

The skull features multiple foramina dedicated strictly or partially to the passage of emissary veins. 

| Name of Emissary Vein | Cranial Foramen | Extracranial Connection | Intracranial Dural Sinus |
| :--- | :--- | :--- | :--- |
| **Parietal emissary vein** | Parietal foramen | Veins of the scalp | [[superior sagittal sinus]] |
| **Mastoid emissary vein** | Mastoid foramen | Veins of the scalp | Sigmoid sinus |
| **Condylar emissary vein** | Posterior condylar canal | Suboccipital venous plexus | Sigmoid sinus |
| **Hypoglossal emissary vein** | Hypoglossal canal | Internal jugular vein | Sigmoid sinus |
| **Emissary veins of Foramen Lacerum** (2-3 veins) | Foramen lacerum | Pharyngeal venous plexus | [[cavernous sinus]] |
| **Emissary vein of Foramen Ovale** | Foramen ovale | pterygoid venous plexus | Cavernous sinus |
| **Emissary vein of Foramen Caecum** | Foramen caecum | Veins from the upper part of the nose | Superior sagittal sinus |
| **Emissary vein of Vesalius** | Sphenoidal emissary foramen (of Vesalius) | Pterygoid venous plexus | Cavernous sinus |

*Note: The data above directly aligns with standard anatomical mapping of the emissary venous pathways.*

> [!warning] Diagram Alert
> cross section of the skull vault showing the layers of the scalp, skull bone, and meninges with an emissary vein connecting the scalp veins to the superior sagittal sinus

### Clinical Anatomy & Applied Aspects

The major clinical significance of emissary veins lies in their potential to act as conduits for the spread of infections from the exterior of the body to the intracranial cavity.

*   **Danger Area of the Scalp:** The 4th layer of the scalp, composed of loose areolar tissue, is famously known as the "danger area of the scalp." It is traversed by numerous valveless emissary veins. Any superficial scalp infection, laceration, or hematoma can easily track inwards through these veins into the superior sagittal sinus, leading to fatal conditions such as meningitis or dural venous sinus thrombosis.
*   **Danger Area of the Face:** Infections originating in the "danger area of the face" (typically the upper lip and lower nose) can spread backwards via the deep facial vein into the pterygoid venous plexus. From there, the infection can track upward through the emissary veins (via the foramen ovale, foramen lacerum, or foramen of Vesalius) directly into the cavernous sinus. This can result in a life-threatening cavernous sinus thrombosis.

### Mnemonic for Emissary Vein Foramina

To remember the major cranial foramina that transmit emissary veins, use the following easy-to-remember mnemonic:

**P**lease **M**ake **C**hildren **H**ave **L**ots **O**f **C**andy!

*   **P** = **P**arietal foramen
*   **M** = **M**astoid foramen
*   **C** = **C**ondylar canal (posterior)
*   **H** = **H**ypoglossal canal
*   **L** = foramen **L**acerum
*   **O** = foramen **O**vale
*   **C** = foramen **C**aecum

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
