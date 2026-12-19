---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 366
---

# Anti-Neutrophil Cytoplasmic Antibody-Associated Vasculitis

### Anti-Neutrophil Cytoplasmic Antibody (ANCA)-Associated Vasculitis

Anti-Neutrophil Cytoplasmic Antibodies ([[Vasculitis|ANCAs]]) are a heterogeneous group of circulating autoantibodies directed against the intracellular constituents—mainly enzymes—of neutrophil primary granules, monocyte lysosomes, and [[Mechanisms maintining Fluidity of Blood|endothelial cells]]. They serve as highly useful diagnostic markers for a specific subset of small vessel vasculitides.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of ANCA-associated vasculitis starting from immune activation to ANCA binding to neutrophils followed by neutrophil degranulation and subsequent endothelial cell damage

#### Classification of ANCAs
Based on the intracellular distribution of the target antigens detected by immunofluorescence, ANCAs are broadly divided into two major types:
1. **Cytoplasmic ANCA (c-ANCA)**: 
   * The target antigen is Proteinase 3 (PR3).
   * Classically associated with [[Granulomatosis with polyangiitis]] (formerly [[Giant Cell Arteritis|Wegener's granulomatosis]]).
2. **Perinuclear ANCA (p-ANCA)**: 
   * The target antigen is Myeloperoxidase (MPO).
   * Classically associated with [[Microscopic polyangiitis]] and [[Churg-Strauss syndrome]].

> **Mnemonic for ANCA Associations:**
> * **C**-ANCA is for **C**-features: **C**-ANCA, anti-PR**3**, causes lung **C**avities, **C**artilage damage (nasal septum), and **C**rescentic glomerulonephritis.
> * **P**-ANCA is for **P**olyangiitis (Microscopic polyangiitis) and **P**ulmonary/allergic issues (Churg-Strauss).

---

### Major ANCA-Associated Vasculitides

#### 1. Granulomatosis with Polyangiitis (GPA)
Historically known as Wegener's Granulomatosis, this is a systemic necrotizing vasculitis predominantly affecting small arteries and characterized by a classic clinical triad:
* **[[Upper respiratory tract]] involvement:** Recurrent sinusitis, purulent nasal discharge, and mucosal ulcerations causing a [[Congenital Syphilis|saddle nose deformity]] (cartilage destruction).
* **[[Lower respiratory tract]] involvement:** Bilateral nodular lung infiltrates, lung cavities, and [[Common Respiratory symptoms#Hemoptysis|hemoptysis]].
* **Renal disease:** Focal necrotizing [[glomerulonephritis]] that often rapidly progresses to Rapidly Progressive Glomerulonephritis (RPGN).

**Microscopic Features:**
* Presence of necrotizing granulomatous inflammation containing epithelioid cells and giant cells.
* Strongly associated with c-ANCA (anti-PR3).

#### 2. Microscopic Polyangiitis (MPA)
Also referred to as [[Leukocytoclastic Vasculitis]] or Hypersensitivity Vasculitis, this is a necrotizing vasculitis that typically affects smaller vessels including venules, capillaries, and arterioles. 
* **Clinical Presentation:** Affects skin, mucous membranes, lungs, brain, heart, gastrointestinal tract, and kidneys. Most notably presents with pulmonary capillaritis and necrotizing glomerulonephritis. 
* **Distinguishing Feature:** Unlike GPA, there is a strict *absence* of granulomas. All lesions tend to be in the same histopathological stage.
* **Microscopic Features:** Fragmented neutrophils undergoing death in and around the blood vessel walls (leukocytoclasia) with fibrinoid necrosis. 
* Strongly associated with p-ANCA (anti-MPO).

#### 3. Churg-Strauss Syndrome (CSS)
Also known as [[Eosinophilic Granulomatosis with Polyangiitis]], this is a rare, small-vessel necrotizing vasculitis that is heavily associated with atopy.
* **Clinical Presentation:** Classically presents with [[bronchial asthma]], [[allergic rhinitis]], and peripheral [[Pulmonary Eosinophilia|eosinophilia]]. 
* **Complications:** Frequently involves the peripheral nerves leading to mononeuritis multiplex, as well as causing skin lesions and cardiovascular complications.
* **Microscopic Features:** Characterized by extravascular necrotizing granulomas heavily infiltrated by [[Neutrophil Structure and Function|eosinophils]].
* Associated with p-ANCA (anti-MPO).

---

### Comparative Features of ANCA-Associated Vasculitides

| Feature | Granulomatosis with Polyangiitis | Microscopic Polyangiitis | Churg-Strauss Syndrome |
| :--- | :--- | :--- | :--- |
| **Old Eponym** | Wegener's Granulomatosis | Leukocytoclastic Vasculitis | Eosinophilic Granulomatosis |
| **Dominant ANCA** | c-ANCA (Anti-PR3) | p-ANCA (Anti-MPO) | p-ANCA (Anti-MPO) |
| **Granuloma Formation** | Present | **Absent** | Present |
| **Asthma / Eosinophilia** | Absent | Absent | **Present** |
| **Classic Clinical Triad / Signs** | Sinusitis, lung cavities, [[Acute renal failure\|Renal failure]] (RPGN) | Pulmonary capillaritis, Necrotizing glomerulonephritis | Bronchial asthma, eosinophilia, mononeuritis multiplex |
| **Affected Vessels** | Small arteries | Capillaries, venules, arterioles | Small arteries, veins |

---

### Clinical & Diagnostic Significance of ANCA
* **Disease Activity:** ANCA titers generally mirror the clinical severity of the disease. 
* **Prognosis:** A rise in ANCA titers after a period of quiescence is a strong predictive marker for disease recurrence or relapse.
* **Pathogenesis mechanism:** Infections or exposure to environmental toxins trigger the release of pro-inflammatory [[Cytokines\|cytokines]] (like [[Biological DMARDs TNF-alpha inhibitors|TNF-alpha]]), causing surface expression of PR3 and MPO on [[Leukocyte Classification#Neutrophils|neutrophils]]. ANCA binding induces massive neutrophil activation and degranulation, leading to endothelial injury and tissue ischemia.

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
