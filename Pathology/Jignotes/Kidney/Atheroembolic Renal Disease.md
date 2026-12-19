---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 716
---

# Atheroembolic Renal Disease

*(Note: The specific detailed pathogenesis, clinical presentation, and microscopic description of cholesterol clefts characteristic of atheroembolic renal disease are not extensively covered in the provided sources. The following response integrates the available source data on atheromatous emboli and renal infarction, supplemented with standard external medical pathology knowledge which you may want to independently verify.)*

**Definition and Aetiopathogenesis**
*   **Atheroembolic Renal Disease** (also known as cholesterol atheroembolic disease) occurs when fragments of an atheromatous plaque break off and embolize into the small vasculature of the kidney.
*   Based on the physical state of the emboli, these are classified as solid atheromatous emboli.
*   The emboli most commonly originate from severe atherosclerosis in the aorta, from an [[Blood Vessels|aortic aneurysm]], or from advanced renal artery atherosclerosis.
*   *External Knowledge:* It is frequently an iatrogenic complication. It is classically triggered by endovascular procedures (like angiography or cardiac catheterization), cardiovascular surgeries, or the administration of [[anticoagulants]] or thrombolytic therapy that destabilize a fragile, ulcerated atheromatous plaque.

**Morphologic Features**

**Gross Pathology**
*   Embolization to the kidneys can lead to renal infarction, which classically presents as multiple, pale, wedge-shaped lesions.
*   The base of the infarct rests just under the renal capsule, with the apex pointing inwards towards the renal medulla.
*   A narrow rim of subcapsular renal tissue is typically spared from infarction because it receives collateral blood supply from capsular vessels.
*   In the first few days, the cut surface is red and congested, but by the end of one week, the infarct becomes typically anaemic, depressed below the surface of the kidney, and pale yellow. 
*   Over time, the necrotic area shrinks and is replaced by a firm, grey-white fibrous scar.

**Microscopic Pathology**
*   The hallmark of an established infarct is coagulative necrosis of the renal parenchyma.
*   Under light microscopy, there are "ghost" outlines of renal tubules and glomeruli without intact nuclei or cytoplasmic content.
*   The margins of the infarct show an inflammatory reaction—initially acute (rich in [[Leukocyte Classification#Neutrophils|neutrophils]]) and later replaced by [[macrophages]] and fibrous tissue.
*   *External Knowledge:* The classic microscopic finding of the embolus itself is the presence of cholesterol clefts within the small renal arteries (e.g., arcuate arteries and interlobular arteries). These appear as needle-shaped, biconvex empty spaces because the lipid content dissolves during routine histological tissue processing.
*   *External Knowledge:* These clefts are often surrounded by a foreign body giant cell reaction and extensive intimal fibrosis, leading to progressive luminal occlusion and chronic ischaemia.

> [!warning] Diagram Alert
> Microscopic drawing of a small renal artery showing biconvex, needle-shaped cholesterol clefts within the lumen, surrounded by a foreign body giant cell reaction and organizing thrombus

**Clinical Features** *(External Knowledge)*
*   **[[Acute Kidney Injury]] (AKI):** Usually develops subacutely (days to weeks) after a triggering vascular procedure.
*   **Cutaneous Signs:** [[Livedo reticularis]] (a purplish, net-like mottled discoloration of the skin) and "blue toe syndrome" due to systemic microembolization.
*   **Laboratory Findings:** Eosinophilia, eosinophiluria, and worsening azotaemia.
*   **Prognosis:** The condition has a poor prognosis as the renal impairment is progressive and often irreversible, leading to [[chronic renal failure]].

### **Comparison Table: Thromboembolic vs. Atheroembolic Renal Infarction**

| Feature | Thromboembolic Renal Infarction | Atheroembolic Renal Disease (Cholesterol Emboli) |
| :--- | :--- | :--- |
| **Nature of Embolus** | Blood clot (solid thromboembolus) | Atheromatous plaque debris (solid) |
| **Common Source** | Mural thrombi from the heart (e.g., left atrium/ventricle) or valvular vegetations | Aortic aneurysms or advanced atherosclerosis |
| **Vessel Size Affected** | Main renal artery or large branches | Small arteries (arcuate arteries, interlobular arteries) *(External Knowledge)* |
| **Microscopic Hallmark** | Large areas of coagulative necrosis | Needle-shaped cholesterol clefts with giant cells *(External Knowledge)* |
| **Clinical Onset** | Acute flank pain, gross haematuria | Subacute renal failure, livedo reticularis *(External Knowledge)* |

**Mnemonic** *(External Knowledge)*
Remember the classical presentation of Atheroembolic disease with the mnemonic **"CLEFT"**:
*   **C** - Cholesterol crystals (needle-shaped clefts)
*   **L** - Livedo reticularis
*   **E** - Eosinophilia / Eosinophiluria
*   **F** - Failure of kidneys (AKI post-angiography)
*   **T** - Toes turn blue ("blue toe syndrome")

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
