---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 357
---

### Vascular Changes in [[Cardiovascular Diseases|Hypertension]]

Hypertension exerts chronic haemodynamic stress on Blood Vessels, primarily affecting small arteries and arterioles. The resulting vascular pathology is collectively termed Arteriolosclerosis (thickening and hardening of the arteriolar walls).

> [!warning] Diagram Alert
> Flowchart demonstrating the effects of hypertension on blood vessels leading to hyaline and hyperplastic arteriolosclerosis

### Patterns of Hypertensive Arteriolosclerosis
There are three main pathological patterns of vascular changes observed in Hypertension, depending on the chronicity and severity of the disease:

#### 1. Hyaline Arteriolosclerosis
This form is frequently associated with benign Hypertension and [[Diabetes Mellitus]], but can also be a physiological change seen in normal aging.
*   **Pathogenesis:** Chronic haemodynamic stress increases endothelial permeability. This leads to the leakage of plasma components and the subsequent deposition of [[Immunoglobulins]], [[Complement System|Complement]], Fibrin, and lipids into the vessel wall. In Diabetes Mellitus, nonenzymatic glycosylation of the basement membrane further increases permeability.
*   **Morphology:** Microscopically, the affected Blood Vessels show a structureless, homogeneous, pink, eosinophilic hyaline thickening of the Tunica Intima and Tunica Media. 
*   **Consequence:** The hyaline deposition causes marked narrowing of the vascular lumen, leading to chronic ischaemic changes in downstream organs, most notably causing Benign Nephrosclerosis in the kidneys.

#### 2. Hyperplastic Arteriolosclerosis
This pattern is classically associated with severe or Malignant Hypertension.
*   **Pathogenesis:** Sudden and severe elevations in blood pressure cause a reactive proliferation of Smooth Muscle Cells and the laying down of new basement membrane material.
*   **Morphology:** The vessel wall exhibits concentric, laminated layers of hyperplastic intimal Smooth Muscle Cells, collagen, and elastic fibres, producing a characteristic Onion-skin appearance. 
*   **Consequence:** This concentric proliferation leads to severe luminal obliteration, critically compromising blood flow. It may be accompanied by mucinous intimal thickening or fibrous intimal thickening.

#### 3. Necrotizing Arteriolitis
This pattern is a hallmark of Malignant Hypertension and often superimposed on preexisting vascular lesions.
*   **Pathogenesis:** Sudden, extreme elevation of blood pressure causes direct physical injury to the vascular endothelium, resulting in Endothelial Damage and permeation of fibrinogen.
*   **Morphology:** Characterised by Fibrinoid Necrosis of the vessel wall. The vessel wall appears brightly eosinophilic and structureless (fibrin-like), accompanied by a sparse infiltrate of acute inflammatory cells and small haemorrhages.

---

### Organ-Specific Vascular Complications

#### Kidney
*   **Benign Hypertension:** Leads to Benign Nephrosclerosis with finely granular cortical surfaces due to ischaemic tubular atrophy.
*   **Malignant Hypertension:** Causes a Flea-bitten Kidney appearance due to pinpoint petechial haemorrhages on the cortical surface, which occur secondary to the rupture of necrotic arterioles.

#### Brain
*   Chronic hypertension weakens the walls of small penetrating arteries, particularly the Lenticulostriate Vessels supplying the basal ganglia.
*   This weakening leads to the formation of Charcot-Bouchard Microaneurysms.
*   Rupture of these microaneurysms is a classic cause of spontaneous Intracerebral Haemorrhage.
*   Small cavitary infarcts known as [[Lacunar Infarcts]] can also form as a complication of thickened, narrowed vessels.

#### Retina
*   **[[Hypertensive Retinopathy]]:** Chronic hypertension leads to intimal thickening, media hyperplasia, and hyaline degeneration of retinal arterioles.
*   **Severe changes:** Microinfarctions cause "soft exudates" (cotton-wool spots), while protein leakage causes "hard exudates". Persistent high pressure can form retinal microaneurysms that rupture to produce flame-shaped haemorrhages.

#### Heart
*   **Hypertensive Heart Disease:** Increased peripheral vascular resistance forces the left ventricle to pump against a higher afterload.
*   This results in compensatory Left Ventricular Hypertrophy (concentric hypertrophy).
*   Microscopically, there is an increase in the transverse diameter of Myocytes and nuclear enlargement, often accompanied by interstitial fibrosis.

> [!warning] Diagram Alert
> Microscopic drawings comparing the cross-section of a normal arteriole, hyaline arteriolosclerosis with pink amorphous thickening, and hyperplastic arteriolosclerosis showing the concentric onion-skin pattern

---
**Mnemonic:**
To remember the progressive vascular changes in **H**ypertension, remember **H-H-N**:
*   **H**yaline arteriolosclerosis (Chronic/Benign)
*   **H**yperplastic arteriolosclerosis (Malignant, onion-skin)
*   **N**ecrotizing arteriolitis (Malignant, fibrinoid necrosis)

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
