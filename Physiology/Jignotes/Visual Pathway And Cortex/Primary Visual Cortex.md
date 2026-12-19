---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1426
---

# Primary Visual Cortex

### Primary Visual Cortex (Striate Cortex)

The Primary Visual Cortex, also known as the Striate Cortex or Brodmann area 17, is the principal visual sensory receiving area of the brain. It is located primarily on the medial surface of the occipital lobe, arrayed along the upper and lower banks of the calcarine fissure. 

#### Afferent Inputs and Pathways
The Primary Visual Cortex receives its primary sensory input from the Lateral Geniculate Nucleus (LGN) of the [[thalamus]] via the [[geniculocalcarine tract]] (also known as visual radiations). 

#### Topographical Organization (Retinotopic Map)
The projection of nerve fibers from the LGN to the visual cortex maintains a strict, point-for-point spatial representation of the [[retina]], creating a highly organized retinotopic map.

*   **Macular Representation:** The [[macula]] (responsible for central, high-acuity vision) is represented near the posterior pole of the occipital lobe. Because of the high density of photoreceptors in the fovea, the macular representation occupies a disproportionately large area of the visual cortex compared to the peripheral retina.
*   **Peripheral Representation:** The peripheral retina is represented more anteriorly along the calcarine fissure.
*   **Superior vs. Inferior Visual Fields:** 
    *   Signals originating from the **lower visual field** (which hit the upper hemiretina) project to the cuneus gyrus, located *above* the calcarine sulcus.
    *   Signals originating from the **upper visual field** (which hit the lower hemiretina) project to the lingual gyrus, located *below* the calcarine sulcus.

> [!warning] Diagram Alert
> map of the primary visual cortex showing representation of the macula at the occipital pole and the peripheral visual fields along the calcarine fissure with cuneus and lingual gyri denoted

> **Mnemonic:**
> To remember the projection of visual fields to the corresponding gyri around the calcarine fissure, remember: **"C-L-U-B"**
> *   **C**uneus = **L**ower visual field
> *   **U**pper visual field = **B**ottom (Lingual gyrus is at the bottom)

#### Cellular Architecture
Like other regions of the neocortex, the Primary Visual Cortex contains six distinct neuronal layers. The input fibers from the Lateral Geniculate Nucleus terminate in specific layers based on their functional pathway:
*   **Magnocellular pathway (M cells):** Carrying signals primarily concerned with motion and depth, these axons terminate in the deepest part of layer 4, specifically **layer 4C**.
*   **Parvocellular pathway (P cells):** Carrying signals concerning form, fine detail, and color, these axons also predominantly terminate in **layer 4C**.
*   **Interlaminar region axons:** Axons carrying additional visual processing signals terminate in **layers 2 and 3** of the visual cortex.

#### Clinical Significance & Lesions
*   **Homonymous Hemianopsia:** Complete destruction of the Primary Visual Cortex on one side (e.g., the right hemisphere) causes complete loss of vision in the contralateral (e.g., the left) visual field.
*   **Macular Sparing:** Ischemic strokes affecting the occipital lobe (typically involving the posterior cerebral artery) often spare the central vision. This macular sparing occurs because the massive macular representation at the occipital pole often receives dual or collateral blood supply from both the middle cerebral artery and posterior cerebral artery.
*   **Quadrantanopsia:** A partial lesion results in partial visual field defects. For example, a localized lesion in the lingual gyrus produces an upper homonymous quadrantanopsia (loss of vision in the contralateral upper visual field).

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
