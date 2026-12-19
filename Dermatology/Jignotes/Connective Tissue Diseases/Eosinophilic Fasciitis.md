---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 154
---

# Eosinophilic Fasciitis

### Eosinophilic Fasciitis (Shulman Disease)

Eosinophilic fasciitis is an acute, rare fibrosing disorder of the connective tissue characterized by severe induration of the skin and subcutaneous tissues, predominantly affecting the fascia. It was first described by Lawrence Shulman in 1974. 

#### Etiology and Triggers
The exact cause remains unknown, but it is strongly associated with specific preceding events and environmental exposures:
*   **Strenuous Muscular Activity:** Classically, patients have engaged in intense physical exertion a few days or weeks prior to the acute onset of symptoms.
*   **Toxic/Environmental Exposures:**
    *   Ingestion of L-tryptophan contaminated with 1,1'-ethylidenebis.
    *   Exposure to trichloroethylene.
    *   Infections such as Borrelia species.
*   **Metabolic Alterations:** Alterations in L-tryptophan metabolism have been noted, with elevated levels of L-kynurenine and quinolinic acid.

#### Pathogenesis
Considerable evidence points to an immune-mediated mechanism with prominent fibrogenic cytokine activity:
*   **Th17-Mediated Pathway:** Supported by current research as a primary driver of the inflammation.
*   **Cytokine Profile:** Abnormalities are similar to atopic patients, characterized by increased production of interleukin-5 (IL-5) and a striking elevation of transforming growth factor-beta 1 (TGF-$\beta$1), which heavily promotes fibroblast activity and collagen deposition.
*   **Cellular Activity:** Clonal populations of circulating T cells have been reported. [[Major histocompatibility complex]] (MHC) class I antigens are upregulated in muscle fibers.

#### Clinical Features
The disease progression typically follows a predictable clinical pattern:
*   **Prodrome:** Acute onset of weakness, fatigability, and painful swelling of the extremities.
*   **Induration Phase:** Severe induration of the skin and subcutaneous tissues, predominantly affecting the forearms and legs.
*   **Morphology:** The skin becomes intensely thickened, edematous, and erythematous.
*   **Key Clinical Signs:** 
    *   ***Peau d'orange* appearance:** A coarse, dimpled texture resembling an orange peel.
    *   **"Dry riverbed" sign (Groove sign):** When the affected arms are raised, the superficial blood vessels draw inward, creating visible linear depressions.
*   **Distribution:** Symmetrically involves the extremities but characteristically **spares the face and hands**.

#### Associated Conditions
While often idiopathic, eosinophilic fasciitis can occur as a paraneoplastic phenomenon or alongside other autoimmune/hematologic disorders:
*   **Malignancies:** [[Polycythemia vera]], metastatic colorectal carcinoma, and [[multiple myeloma]].
*   **Autoimmune/Other:** [[Pernicious anemia]] and [[IgA nephropathy]].

> [!warning] Diagram Alert
> illustration comparing the visual presentation of eosinophilic fasciitis showing the dry riverbed sign on the forearm versus the tight sclerodactyly of systemic sclerosis on the hands

#### Investigations and Histopathology

**Laboratory Findings**
*   Peripheral blood eosinophilia: Present in most cases, ranging from 10% to 40%.
*   Elevated ESR (ESR).
*   Hypergammaglobulinemia.

**Imaging**
*   [[Computed Tomographyscan|Computed tomography]] (CT) and [[magnetic resonance imaging]] (MRI) can effectively demonstrate fascial thickening and may obviate the need for a deep biopsy in some cases. 

**Histopathology**
A deep biopsy (including skin, fat, fascia, and subfascial muscle) is the gold standard for definitive diagnosis.
*   **Fascial Changes:** Massive thickening of the fascia and deep subcutaneous septa.
*   **Inflammatory Infiltrate:** Patchy lymphohistiocytic infiltrate and plasma cell infiltrate in the fascia and subfascial muscle.
*   **Cellular Composition:** Predominantly composed of [[macrophages]] and [[lymphocytes]] (often a CD8+ T lymphocyte predominance). Cytotoxic CD8+ T lymphocytes can be demonstrated by granzyme B staining.
*   **Eosinophils in Tissue:** Curiously, despite high peripheral [[Pulmonary Eosinophilia|eosinophilia]], [[Neutrophil Structure and Function|eosinophils]] may or may not be prominently present in the affected fascia.

#### Differential Diagnosis
The primary differential diagnosis is systemic scleroderma. Proper differentiation is critical for management and prognosis.

| Feature | Eosinophilic Fasciitis | Systemic Scleroderma |
| :--- | :--- | :--- |
| **Onset** | Acute (often after strenuous exercise) | Insidious, chronic |
| **Skin Appearance** | Coarse, *peau d'orange*, "dry riverbed" sign | Smooth, taut, shiny, hidebound |
| **Acrofacial Involvement** | Hands and face are **spared** | Hands (sclerodactyly) and face are heavily involved |
| **Raynaud Phenomenon** | Absent | Typically present |
| **Nailfold Capillaries** | Normal | Dilated loops / hemorrhage |
| **Corticosteroid Response**| Highly responsive | Poorly responsive |

#### Management
*   **First-line Therapy:** Systemic corticosteroids are the standard of care and typically yield a highly favorable and rapid response, particularly when started early.
*   **Refractory Cases:** In steroid-resistant eosinophilic fasciitis, biologic therapies such as [[infliximab]] (a TNF-alpha inhibitor) may be highly effective.

***

**Mnemonic to remember Eosinophilic Fasciitis:**
Think of the word **FASCIA**:
*   **F**atigability / Forearms & lower legs affected
*   **A**rms raised show "dry riverbed" sign
*   **S**trenuous exercise trigger / **S**pares hands and face
*   **C**orticosteroid responsive
*   **I**nduration with *peau d'orange* appearance
*   **A**ssociated with L-tryptophan and peripheral eosinophilia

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
