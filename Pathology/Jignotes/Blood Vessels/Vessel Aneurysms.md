---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 362
---
# Vessel Aneurysms

### Definition and Pathogenesis
An [[aneurysm]] is defined as a permanent abnormal dilatation of a blood vessel occurring due to congenital or acquired weakening or destruction of the vessel wall. It is most commonly seen in large elastic arteries, especially the aorta and its major branches. 

Vascular aneurysms result from a structural weakness of the vessel wall caused by aberrant [[Cytokines|TGF-β signaling]], loss of smooth muscle cells (SMCs), and changes in the [[Pathogenesis of Atherosclerosis|extracellular matrix]] (ECM). These alterations can result from ischaemia, genetic defects, or defective matrix remodeling.

> [!warning] Diagram Alert
> Cross-sectional illustrations of a normal blood vessel compared with a true saccular aneurysm, a true fusiform aneurysm, a false aneurysm with a hematoma, and a vascular dissection showing an intimal tear

---

### Classification of Aneurysms
Aneurysms can be categorized based on their wall composition, their gross shape, or their underlying pathogenetic mechanism. 

#### 1. Based on the Composition of the Wall
*   **True aneurysm:** Composed of all the layers of the vessel wall (intima, media, and adventitia) or the thinned-out wall of the [[heart]].
*   **False aneurysm (or pseudoaneurysm):** A breach in the vascular wall leads to the formation of an intravascular haematoma bounded externally by adherent extravascular tissues. This usually occurs secondary to trauma.

#### 2. Based on Shape
*Mnemonic to remember aneurysm shapes: **S**ome **F**ast **C**ars **S**peed **R**apidly*
*   **S**accular: Large spherical outpouching.
*   **F**usiform: Spindle-shaped dilatation.
*   **C**ylindrical: Continuous parallel dilatation.
*   **S**erpentine (or varicose): Tortuous dilatation.
*   **R**acemose: Mass of intercommunicating small arteries and veins.

#### 3. Based on Pathogenetic Mechanisms
*Mnemonic to remember pathogenetic types: **A**ll **S**tudents **D**eserve **M**edical **B**reaks*

| Pathogenetic Mechanism | Description |
| :--- | :--- |
| **A**therosclerotic (Arteriosclerotic aneurysm) | The most common type of aneurysm encountered in clinical practice. |
| **S**yphilitic (Luetic aneurysm) | Typically found in the tertiary stage of [[syphilis]]. |
| **D**issecting (Dissecting haematoma) | [[Blood]] enters the wall of the vessel through a tear and separates the layers. |
| **M**ycotic (Mycotic aneurysm) | Results from the weakening of the arterial wall by a microbial infection. |
| **B**erry (Berry aneurysm) | Small malformations typically located in the [[Circle of Willis]] at the base of the brain. |

---

### Major Clinical Syndromes

#### Abdominal Aortic Aneurysms (AAA)
*   **Presentation:** Can present as a palpable, pulsatile abdominal mass.
*   **Complications:** 
    *   Catastrophic blood loss due to fatal rupture.
    *   Occlusion of branches leading to ischaemic injury in the [[kidney]], [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (GIT), and spine.
    *   [[Embolism]] arising from an atheroma or mural thrombus.
    *   Compression of the [[ureter]] or erosion of a vertebra, presenting as deep, boring, visceral pain felt most prominently in the lumbosacral region.

#### Thoracic Aortic Aneurysms
*   **Pathogenesis:** Most commonly associated with [[Systemic hypertension|hypertension]]. They may also be associated with connective tissue disorders, such as [[Marfan syndrome]].
*   **Clinical Consequences:**
    *   Breathing difficulty due to compression of the [[lung]] and airways.
    *   Difficulty in swallowing due to compression of the oesophagus.
    *   Chronic cough resulting from compression of the recurrent laryngeal nerve.
    *   Costovertebral pain due to the erosion of a rib or vertebra.
    *   [[Heart failure]] triggered by aortic valvular dilation and insufficiency.
    *   Catastrophic blood loss due to rupture.

#### Aortic Dissection
*   **Pathology:** An intimal tear allows blood to dissect the media; characteristically, it separates the intima and inner two-thirds of the media on one side from the outer one-third of the media and the adventitia on the other. 
*   **Double barrel aorta:** In 10% of dissecting aneurysms, a second intimal tear is seen in the distal part of the dissection. Blood enters the false lumen through the proximal tear and re-enters the true lumen through the distal tear.
*   **Chronic dissection:** If the patient survives, the false lumen may eventually develop an endothelial lining.


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
