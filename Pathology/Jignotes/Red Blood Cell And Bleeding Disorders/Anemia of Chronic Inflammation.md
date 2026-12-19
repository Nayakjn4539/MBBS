---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 495
---


# Anemia of Chronic Inflammation (Anemia of Chronic Disease)

Anemia of chronic disease (ACD), also referred to as Anemia of chronic inflammation, is the most common form of [[Definition and Classification of Anemia|Anemia]] encountered among hospitalized patients. It is fundamentally a disorder of impaired Iron utilization despite the body having adequate or even increased Iron stores.

### Aetiology
The disease categories classically associated with this type of anemia include:
*   **Chronic infections:** Examples include [[Tuberculosis]], Urinary tract infection, [[Bronchiectasis]], Infections Of Bone, and Subacute bacterial endocarditis.
*   **Chronic immune-mediated inflammation:** Autoimmune conditions such as [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and [[Systemic lupus erythematosus]].
*   **Malignancy:** [[Hodgkin lymphoma]], as well as disseminated carcinomas and sarcomas.

### Pathogenesis
The central mechanism in ACD is a blockade in the release of Storage iron from [[Macrophages]] for the process of [[Erythropoiesis]], which is largely driven by inflammatory mediators.

> [!warning] Diagram Alert
> Pathogenesis of anemia of chronic disease showing chronic inflammation triggering cytokine release, resulting in increased hepcidin production, iron sequestration in macrophages, and inhibited erythropoiesis

1. **Iron Sequestration via Hepcidin:** Chronic inflammation and infection stimulate [[Monocytes]] and [[T lymphocytes]] to secrete [[Cytokines]] (such as Tumor necrosis factor and Interleukin-6). These cytokines induce the liver to produce **Hepcidin**, which acts as the master regulator of Iron metabolism. Elevated Hepcidin restricts the movement of iron from the Reticuloendothelial system (RES), leading to iron sequestration within the Macrophages.
2. **Role of Lactoferrin:** Inflammatory cells release Lactoferrin, a protein that avidly binds free iron. This further restricts iron availability for the developing Erythroid cells.
3. **Blunted Erythropoietin Response:** Patients exhibit inadequate production of, and a poor marrow response to, [[Erythropoietin]].
4. **Direct Marrow Suppression:** Inflammatory cytokines exert direct inhibition on the proliferation of Erythroid progenitor cells.
5. **Shortened RBC Lifespan:** There is a mildly shortened Red cell survival.

### Laboratory Diagnosis

**Peripheral Blood Smear (PBS)**
*   The blood picture typically begins as a **normocytic normochromic anemia**, but over time and with disease progression, it often manifests as a **microcytic hypochromic anemia**.

> **💡 Mnemonic:**
> To easily recall the differential diagnosis for Microcytic Hypochromic Anemias, remember the acronym **SITA**:
> *   **S** – Sideroblastic anemia
> *   **I** – [[Iron deficiency anemia]]
> *   **T** – [[Thalassemia]]
> *   **A** – Anemia of chronic disease

**Biochemical Iron Profile**
The biochemical iron panel is crucial for distinguishing ACD from true Iron deficiency anemia.
*   **Serum iron:** Decreased.
*   **Total iron-binding capacity (TIBC):** Decreased or low-normal.
*   **Serum ferritin:** Normal or Increased (Ferritin is an acute-phase reactant and rises during inflammation).
*   **Hepcidin:** Increased.

| Parameter | Anemia of chronic disease | Iron deficiency anemia |
| :--- | :--- | :--- |
| **Serum iron** | Low | Low |
| **TIBC** | Low | High |
| **Serum ferritin** | Normal or High | Low |
| **Hepcidin** | High | Low |

**Bone Marrow Examination**
*   **Cellularity:** Usually normal or exhibits mild reactive hyperplasia.
*   **Iron Stain (Prussian blue stain):** This is the definitive test. It demonstrates an *increased* amount of Storage iron sequestered within the Macrophages of the Reticuloendothelial system, accompanied by a complete lack of stainable iron in the developing Erythroblasts (sideroblasts).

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
