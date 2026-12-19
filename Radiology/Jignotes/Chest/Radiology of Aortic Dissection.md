---
status: pending
tags: []
subject: Radiology
topic: Chest
up: 97
---

# Radiology of Aortic Dissection

## Definition and Pathophysiology
Aortic dissection is a devastating, life-threatening cardiovascular emergency defined by the separation of the layers of the aortic intima. It originates with an intimal tear that allows blood to communicate with the vessel wall, creating a **true lumen** and a newly formed **false lumen**. 

The condition is often a result of medial degeneration and is strongly driven by hemodynamic stress.

*   **Classic Presentation:** Sudden, agonizing, severe "razor-sharp" or tearing pain radiating to the chest or back.
*   **Complications:** Rupture into the pericardium causing cardiac tamponade, end-organ ischemia (e.g., renal artery dissection causing anuria or acute hypertension), paraplegia (intercostal/lumbar artery occlusion), and mesenteric ischemia.

### Risk Factors (Mnemonic: *TEAR*)
*   ***T*rauma / Takayasu's:** Rapid deceleration injuries or arteritis.
*   ***E*hlers-Danlos / Exertion:** Connective tissue disorders or extreme physical exertion.
*   ***A*nomalies / Atherosclerosis:** Bicuspid aortic valve, aortic stenosis, coarctation.
*   ***R*heumatic / *R*aised Pressure (Hypertension):** Uncontrolled hypertension is the most important and common predisposing factor. Pregnancy is also a notable risk factor in young females.

---

## Classification Systems
Accurate classification is crucial because it dictates the management strategy. The two primary systems are the **Stanford** and **DeBakey** classifications.

| System | Classification | Description | Management |
| :--- | :--- | :--- | :--- |
| **Stanford** | **Type A** | Involves the **ascending aorta** (may also extend to arch/descending). | **Surgical emergency** (Dacron graft). |
| | **Type B** | Involves *only* the **descending aorta** (distal to the left subclavian artery). | **Medical / Conservative** (Blood pressure control). |
| **DeBakey** | **Type I** | Originates in ascending aorta, propagates to aortic arch and descending aorta (often to iliacs). | Surgical. |
| | **Type II** | Originates in and is confined to the **ascending aorta** (Most common type in Marfan syndrome). | Surgical. |
| | **Type III** | Originates in **descending aorta** (distal to left subclavian).<br>• *Type IIIa:* Limited to thoracic aorta.<br>• *Type IIIb:* Extends into the abdominal aorta. | Medical. |

---

## Imaging Modalities and Key Findings

### 1. Chest X-Ray (CXR)
The CXR is the initial screening tool. While it may occasionally be normal, it frequently shows subtle or distinct signs of mediastinal hemorrhage and aortic wall expansion. 

**Key CXR Signs (Mnemonic: *WIDE*)**
*   ***W*idened Mediastinum:** Width >8 cm above the carina, or a mediastinum-to-chest ratio >25%.
*   ***I*ntimal Calcium Displacement (Calcium Sign):** Medial displacement of intimal calcification into the aortic lumen (>1 cm from the outer aortic margin). 
*   ***D*ouble Density / Deviation:** A double density within the aortic arch representing the false lumen. Rightward deviation of the trachea or nasogastric tube. Depression of the left main bronchus.
*   ***E*ffusions and Extrapleural Caps:** Left-sided pleural effusion (hemothorax) occurs in about 20% of cases. A left apical pleural cap may also be present.

### 2. Computed Tomography (CT) Angiography
CT Angiography (specifically ECG-gated to avoid pulsation artifacts) is the **Investigation of Choice (IOC)** for confirming aortic dissection. #pyqpg26 

**Diagnostic CT Findings:**
*   **Intimal Flap:** The hallmark sign. A radiolucent line dividing the contrast-opacified aorta into a true lumen and a false lumen.
*   **Cobweb Sign:** Slender, linear strands of tissue (residual media) crossing the false lumen.
*   **Beak Sign:** An acute angle formed between the dissection flap and the outer vessel wall at the terminal end of the false lumen.
*   **Differential Flow:** Variable contrast enhancement between the true and false lumens helps distinguish them. The false lumen often shows delayed enhancement or thrombosis. 

**Warning Signs of Impending Rupture on CT:**
*   **Crescent Sign:** A crescentic hyperattenuation within the aortic wall on *unenhanced CT*, representing acute intramural hematoma.
*   **Draped Aorta Sign:** The aorta appears draped over the anterior surface of the vertebral body, indicating contained leak or severe weakness.

### 3. Magnetic Resonance Imaging (MRI) / MRA
MRI is highly accurate and is the preferred gold standard alternative when iodinated contrast is contraindicated (e.g., severe renal failure).
*   **Spin-Echo (Black Blood):** Flowing blood appears as a signal void, highlighting the intimal flap.
*   **Gradient-Echo (White Blood):** Cine sequences show blood flow dynamics, turbulence, and aortic regurgitation.
*   **Phase-Contrast MRI:** Superb at differentiating true and false lumens by plotting flow velocities and showing reverse/slow flow in the false lumen.

### 4. Echocardiography 
*   **Transesophageal Echocardiography (TEE):** The best bedside/emergency test for hemodynamically unstable patients. TEE provides exquisite detail of the aortic root and descending aorta, easily demonstrating the intimal flap. 
*   *Limitation:* The upper ascending aorta and the aortic arch can be "blind spots" due to acoustic shadowing from the air-filled trachea and bronchi. 

---

## Acute Aortic Syndromes 
Aortic dissection belongs to a spectrum of "Acute Aortic Syndromes" that share similar clinical presentations and pathophysiology. 

| Syndrome | Pathophysiology | Key Imaging Findings |
| :--- | :--- | :--- |
| **Classic Aortic Dissection** | Visible intimal tear with blood splitting the medial layer. | Contrast-enhanced intimal flap dividing true and false lumens. |
| **Intramural Hematoma (IMH)** | Rupture of the *vasa vasorum* causing bleeding directly into the media. Usually **no visible intimal tear**. | Unenhanced CT: **Crescentic hyperattenuation** in the aortic wall that does not enhance with contrast. May progress to classic dissection. |
| **Penetrating Aortic Ulcer (PAU)** | Focal, deep ulceration of an atherosclerotic plaque penetrating through the internal elastic lamina into the media. | Contrast-filled focal outpouching extending beyond the expected margin of the aortic wall, often with surrounding hematoma/stranding. |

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
