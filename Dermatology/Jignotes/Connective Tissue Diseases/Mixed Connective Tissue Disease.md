---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 153
---

# Mixed Connective Tissue Disease

### **Mixed Connective Tissue Disease (MCTD)**

**Definition & Core Concepts**
*   **MCTD** is a distinct autoimmune connective tissue disease defined by the presence of overlapping clinical features of [[systemic lupus erythematosus]] (SLE), [[systemic sclerosis]] (SSc), and [[dermatomyositis]] (DM).
*   It is uniquely characterized by high titers of anti-RNP antibodies in the absence of anti-Sm antibodies.
*   *Differentiation from similar terms:*
    *   **Overlap syndrome**: A combination of diseases where a patient simultaneously complies with the established diagnostic criteria for multiple distinct connective tissue diseases. MCTD is *not* synonymous with this.
    *   **Undifferentiated connective tissue disease (UCTD)**: Refers to patients with a connective tissue disease who have not yet developed a specifically defined disease. Only about 4% of patients with UCTD go on to develop MCTD.

> [!warning] Diagram Alert
> flowchart showing the clinical and laboratory differentiation between mixed connective tissue disease, overlap syndrome, and undifferentiated connective tissue disease

**Clinical Features**
MCTD presents with a spectrum of mucocutaneous and systemic findings reflecting its overlapping nature.

*Cutaneous & Musculoskeletal Findings*
*   **[[Raynaud phenomenon]]**: Often an early and outstanding feature.
*   **[[Sickle Cell disease|Dactylitis]]**: Swollen hands with a characteristic "sausage-like" appearance of the fingers.
*   **Arthralgias** and nondeforming [[arthritis]].
*   **Inflammatory myopathy** and muscle weakness.
*   **Lupus-like and DM-like skin lesions**:
    *   Malar rash.
    *   Gottron's papules.
    *   Periungual telangiectasia.
    *   Mucosal ulcerations.
*   **[[Vasculitis]]**: Can manifest systemically or cutaneously as palpable purpura, [[erythema nodosum]], or leg ulcers.

*Systemic Findings*
*   **Gastrointestinal**: Esophageal dysmotility and esophageal dysfunction.
*   **Pulmonary**: Pulmonary involvement is common, frequently presenting as pulmonary fibrosis or [[pulmonary arterial hypertension]].
*   **Other organs**: Renal involvement and neuropsychiatric disease are generally less common compared to classic SLE, but can occur.

> **Mnemonic for Key Clinical Features of MCTD:**
> **"M C T D"**
> **M** – **M**yopathy / **M**alar rash
> **C** – **C**irculation issues (Raynaud phenomenon) / **C**hoking (esophageal dysmotility)
> **T** – **T**iters of anti-RNP antibodies are high
> **D** – **D**actylitis (sausage-like fingers)

**Diagnostic Investigations & Laboratory Findings**

| Test / Investigation | Characteristic Findings in MCTD |
| :--- | :--- |
| **Antinuclear antibodies (ANA)** | 100% positive; typically demonstrates a speckled or particulate pattern reflecting the RNP antibodies. |
| **Extractable nuclear antigen (ENA)** | High titer of anti-RNP antibodies (sensitive to digestion with ribonuclease) is diagnostic. |
| **Anti-Sm antibodies** | Classically **absent** (helps differentiate MCTD from SLE). |
| **Anti-TS1-RNA antibodies** | Presence of these specific antibodies appears to define a subpopulation of patients with a predominance of lupus-like clinical features. |
| **Direct immunofluorescence (DIF) of Skin** | Distinctive finding: Particulate/speckled staining of epidermal nuclei (particulate epidermal nuclear IgG deposition). |

**Prognosis & Mortality**
While some manifestations of MCTD are relatively benign, the condition can progress to severe, life-threatening complications.

*   **High-Risk Prognostic Factors**:
    *   Younger age of onset.
    *   Presence of [[pulmonary hypertension]].
    *   Severe Raynaud phenomenon.
    *   Presence of [[livedo reticularis]].
*   **Major Causes of Death**:
    *   Pulmonary arterial hypertension and pulmonary fibrosis.
    *   Cardiovascular events.
    *   Renal disease.
    *   Central nervous system disease (CNS disease).
    *   [[Thrombotic Thrombocytopenic Purpura]] (TTP).
    *   Systemic infections.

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
