---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 609
---

### Crohn Disease

Crohn disease, also referred to as terminal ileitis, regional enteritis, or granulomatous colitis, is a chronic systemic inflammatory disease that predominantly affects the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. While it can involve any portion of the bowel, it most commonly targets a 15-25 cm segment of the terminal ileum, often extending into the caecum and ascending colon. 

#### Etiology and Risk Factors
The exact cause of the disease remains elusive, but multiple triggers and associations have been proposed:
*   **Microbial Factors:** Infectious agents such as Mycobacterium paratuberculosis, *[[Enteric Fever|Salmonella]]*, *[[Shigella]]*, and *Helicobacter* are suspected triggers.
*   **Psychosocial Factors:** Severe psychological stress, interpersonal conflicts, and major life events can exacerbate the symptoms.
*   **Smoking:** Cigarette smoking is a strongly recognized risk factor for the development and progression of the disease.
*   **Medications:** Long-term use of [[oral contraceptives]] has been linked to an increased risk of developing the condition.

#### Gross Pathology
*   **Distribution Pattern:** The disease is classically characterized by multiple, well-demarcated segments of bowel involvement separated by intervening uninvolved normal mucosa, known as skip areas or skip lesions.
*   **Bowel Wall:** The affected bowel wall becomes markedly thickened and hard, taking on a characteristic hose pipe appearance, which leads to a significantly narrowed bowel lumen.
*   **Mucosal Surface:** The mucosa demonstrates serpiginous ulcers presenting as deep, knife-like fissures.
*   **Cobblestone Appearance:** The surviving mucosa intervening between the ulcers becomes swollen and elevated, creating a classic cobblestone appearance.
*   **Serosa:** The outermost layer may be studded with minute granulomas.

> [!warning] Diagram Alert
> gross and microscopic pathology of crohn disease illustrating skip lesions, thickened hose-pipe bowel wall, cobblestone mucosa, and transmural inflammation with deep knife-like fissures

#### Microscopic Pathology
*   **Inflammatory Infiltrate:** The hallmark of the disease is a transmural inflammatory cell infiltrate that involves all layers of the bowel wall, composed primarily of [[lymphocytes]], plasma cells, and [[macrophages]].
*   **Granulomas:** Non-caseating, sarcoid-like granulomas are found in about 60% of cases within all layers of the affected bowel wall and often in the regional [[lymph nodes]].
*   **Ulceration:** There is patchy mucosal ulceration that forms deep clefts or fissures penetrating into the bowel wall.
*   **Submucosal Changes:** The submucosa is notably widened due to oedema and the presence of prominent lymphoid aggregates.
*   **Fibrosis:** In chronic stages, [[fibrosis]] becomes increasingly prominent across all layers, disrupting the muscularis.
*   **Crypts:** Crypt abscesses are less common compared to ulcerative colitis.

#### Immunologic Features
*   **T-Cell Profile:** The inflammatory response is mediated predominantly by CD4+ TH1 cells.
*   **Cytokine Profile:** Driven by elevated levels of INF-γ, TNF, and [[Interleukins|IL-12]].
*   **Antibodies:** Patients commonly test positive for Anti-saccharomyces cerevisiae antibodies (ASCA).
*   **HLA Association:** The disease exhibits a strong association with HLA-DR.

#### Clinical Complications
1.  **Fistulae:** The deep, transmural fissures commonly lead to the formation of internal and external fistulae (occurring in about 10% of cases).
2.  **Strictures:** Chronic transmural inflammation and subsequent healing result in frequent fibrous strictures.
3.  **Malignancy:** Malignant transformation is rare; however, when it occurs, [[lymphoma]] is more frequent than carcinoma.

#### Mnemonic for Key Features
To remember the classical clinical and radiological findings of Crohn Disease, use the mnemonic **SISTER MACC**:
*   **S** – **S**kip lesions.
*   **I** – **I**leum (most common site of involvement).
*   **S** – **S**tring sign of Kantor (seen on radiology due to strictures).
*   **T** – **T**ransmural inflammation (involving the entire thickness of the wall).
*   **R** – **R**ectum is typically spared.

#### Comparison: Crohn Disease vs. Ulcerative Colitis

| Feature | Crohn Disease | [[Ulcerative Colitis]] |
| :--- | :--- | :--- |
| **Lesion Pattern** | Segmental with skip lesions | Continuous lesions |
| **Depth of Inflammation** | Typically transmural | Limited to mucosal and submucosal layers |
| **Mucosal Appearance** | Cobblestone appearance | Haemorrhagic mucosa with no cobblestoning |
| **Ulcers** | Deep, knife-like or serpiginous | Superficial and broad-based |
| **Granulomas** | Present (non-caseating granulomas) | Absent |
| **Wall Changes** | Thick and rubbery (hose-pipe) | Distension risk (e.g., toxic megacolon) |
| **Fibrosis and Strictures** | Common | Rare or absent |
| **Fistula Formation** | Common (internal and external) | Extremely rare |
| **Pseudopolyps** | Rarely seen | Commonly present |
| **Immune Mediation** | CD4+ TH1 cells | CD4+ TH2 cells |
| **Serology** | ASCA positive | p-ANCA positive |
| **Smoking** | Recognized risk factor | Protective factor |
| **Malignant Potential** | Rare (lymphoma > carcinoma) | Higher risk with long-standing disease (carcinoma > lymphoma) |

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
