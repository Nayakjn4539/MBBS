---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 710
---

# Nephrosclerosis

Nephrosclerosis refers to the characteristic structural changes in the renal arteries and arterioles resulting from long-standing primary hypertension or essential hypertension. It is a major vascular cause of tubulointerstitial pathology, leading to progressive renal vascular occlusion which ultimately terminates in ischaemia and [[Tissue Necrosis|necrosis]] of the renal tissue. 

Based on the severity and clinical course of the underlying [[Systemic hypertension|hypertension]], it is classified into two major types:
1. **Benign Nephrosclerosis**
2. **Malignant Nephrosclerosis**

---

### 1. Benign Nephrosclerosis

This condition develops as a chronic response to long-standing, mild to moderate benign hypertension. 

#### Pathogenesis and Microscopic Features
*   **Vascular Lesion:** The hallmark finding is **hyaline arteriolosclerosis**. 
*   **Mechanism:** Increased pressure causes endothelial injury, leading to increased protein deposition within the vessel walls.
*   **Morphology:** The arteriolar wall becomes thickened and hyalinized (glassy and pink on H&E stain), which results in marked narrowing of the vascular lumen.
*   **Renal Consequences:** The chronic luminal narrowing restricts blood flow, causing progressive ischaemia, tubular atrophy, and interstitial fibrosis, which eventually shrinks the kidney into a small, contracted state.

---

### 2. Malignant Nephrosclerosis

This condition is an acute, severe vascular injury associated with **malignant hypertension**. It frequently superimposes on pre-existing benign nephrosclerosis.

#### Gross Morphologic Features
*   **Size and Appearance:** The kidneys are typically enlarged and oedematous.
*   **Surface:** Multiple tiny petechial haemorrhages are scattered across the cortical surface, producing the highly characteristic **flea-bitten kidney** appearance. 
*   **Cut Surface:** Exhibits a red and yellow mottled appearance.

#### Microscopic Features
The vascular changes are severe, predominantly involving the arterioles, and present in two characteristic forms:
*   **Hyperplastic intimal sclerosis** *(also known as hyperplastic arteriolosclerosis)*: 
    *   Characterized by **onionskin proliferation**.
    *   Consists of concentric laminae of proliferated smooth muscle cells, [[Alveolar-Capillary Membrane|collagen]], and basement membranes.
    *   Results in complete or near-complete luminal obliteration.
*   **Necrotising arteriolitis**:
    *   Develops on top of pre-existing hyaline arteriolosclerosis.
    *   The vessel wall undergoes **fibrinoid necrosis** (a pink, smudge-like deposition of fibrin-like material).
    *   Accompanied by an infiltrate of acute inflammatory cells and small haemorrhages.

#### Parenchymal Changes
*   The profound and rapid vascular narrowing leads to prominent ischaemic changes.
*   These include marked tubular loss, fine interstitial fibrosis, and distinct foci of infarction necrosis.

> [!warning] Diagram Alert
> Microscopic comparison showing a vessel with thickened, pink, amorphous walls representing hyaline arteriolosclerosis next to a vessel showing concentric, layered onion-skinning representing hyperplastic arteriolosclerosis

---

### Summary and Comparison

| Feature | Benign Nephrosclerosis | Malignant Nephrosclerosis |
| :--- | :--- | :--- |
| **Associated Condition** | Benign hypertension | Malignant hypertension |
| **Gross Appearance** | Small, contracted kidney | Enlarged, oedematous, flea-bitten kidney |
| **Primary Vascular Lesion** | Hyaline arteriolosclerosis | Hyperplastic arteriolosclerosis and Necrotising arteriolitis |
| **Key Microscopic Descriptor** | Thickened, hyalinized walls | Onionskin proliferation, Fibrinoid necrosis |
| **Parenchymal Effects** | Slow ischaemia, interstitial fibrosis | Acute ischaemia, foci of infarction necrosis, tubular loss |

> **Mnemonic:** 
> To remember the features of Malignant Nephrosclerosis, remember **MHO-F**:
> **M** - **M**alignant Hypertension
> **H** - **H**yperplastic intimal sclerosis
> **O** - **O**nionskin appearance
> **F** - **F**lea-bitten kidney & **F**ibrinoid necrosis

> [!warning] Diagram Alert
> Gross appearance of a kidney with multiple cortical petechial haemorrhages illustrating the classic flea-bitten kidney of malignant nephrosclerosis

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
