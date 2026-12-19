---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 373
---

# Granulomatosis with Polyangiitis

### Granulomatosis with Polyangiitis (GPA)

Granulomatosis with polyangiitis (formerly known as [[Wegener granulomatosis]]) is a systemic necrotizing vasculitis that primarily affects the small- to medium-sized vessels, including capillaries, veins, and arteries. It is characterized by severe inflammation and tissue damage, predominantly impacting the respiratory and renal systems.

#### The Classic Clinicopathological Triad
The disease is defined morphologically and clinically by a highly characteristic triad:
1. **Necrotizing granulomas**: Involving the upper respiratory tract (ear, nose, sinuses, and throat) and/or the lower respiratory tract (lungs).
2. **Necrotizing granulomatous vasculitis**: Affecting small- to medium-sized blood vessels.
3. **Renal disease**: Specifically, focal necrotizing crescentic glomerulonephritis.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of c-ANCA mediated vascular injury leading to the classic triad in Granulomatosis with Polyangiitis

---

#### Etiology and Pathogenesis
The exact cause of Granulomatosis with polyangiitis remains elusive, but the disease is driven by aberrant immune responses:
* **Hypersensitivity Reaction:** The condition is thought to represent a T-cell-mediated hypersensitivity response triggered by an inhaled infectious or environmental agent.
* **Autoantibodies:** It is strongly associated with Antineutrophil cytoplasmic antibodies (ANCA). Specifically, patients are usually **c-ANCA positive**. 
* **Target Antigen:** The c-ANCA antibodies are directed against **proteinase 3** (PR3) located within the cytoplasmic granules of [[Leukocyte Classification#Neutrophils|neutrophils]].

---

#### Clinical Features
The clinical presentation depends on the vascular beds affected but typically features prominent respiratory and renal symptoms:
* **Upper Respiratory Tract:** Patients frequently present with sinusitis and a "stuffy nose".
* **Lower Respiratory Tract:** Lung cavities and symptoms like cough are common.
* **Renal System:** Renal involvement manifests as [[hematuria]] (traces of blood in the urine) and can progress rapidly to permanent kidney damage due to rapidly progressive glomerulonephritis (RPGN).
* **Ophthalmic:** Patients may also present with a "sore eye" or other ocular inflammations.

---

#### Morphology and Histopathology
The histopathological evaluation is the gold standard for confirming the diagnosis, showcasing characteristic destructive lesions:

**Gross Pathology:**
* **Lungs:** The lungs display large, nodular lesions that are often centrally cavitating.

**Microscopic Features:**
* **Vessels:** The affected vessels demonstrate [[vasculitis]] with adjacent [[granulomatous inflammation]]. 
* **Cellular Infiltrate:** The inflammatory infiltrate is rich in [[lymphocytes]], [[macrophages]], and neutrophils, with the presence of epithelioid cells and giant cells being a hallmark. Eosinophils are rarely a prominent feature.
* **Kidneys:** Renal biopsy typically reveals focal necrotizing crescentic glomerulonephritis.

| Feature | Granulomatosis with Polyangiitis (GPA) |
| :--- | :--- |
| **Vessels Affected** | Small-sized arteries, capillaries, and veins |
| **Primary Autoantibody** | c-ANCA (Anti-proteinase-3) |
| **Characteristic Cells** | Lymphocytes, macrophages, neutrophils, and giant cells |
| **Renal Lesion** | Crescentic glomerulonephritis |
| **Lung Lesion** | Large, nodular, centrally cavitating lesions |

---

#### 🧠 Mnemonic to Remember GPA (Wegener's)
To remember the core features of the disease, use the mnemonic **"C-ANCA"**:
* **C** - **C**avitating lung lesions & **C**rescentic glomerulonephritis
* **A** - **A**utoimmune (T-cell hypersensitivity)
* **N** - **N**ose/Nasopharynx involvement (Sinusitis/stuffy nose)
* **C** - **c**-ANCA positive (Anti-proteinase 3)
* **A** - **A**rteritis (Small to medium vessel necrotizing vasculitis)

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
