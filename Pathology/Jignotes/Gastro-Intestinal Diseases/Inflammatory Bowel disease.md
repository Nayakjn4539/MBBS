---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 608
---

# Inflammatory Bowel disease

### Inflammatory Bowel Disease (IBD)

Inflammatory bowel disease is a chronic relapsing inflammatory disorder of unknown origin. It results from an abnormal immune response to normal gut flora or self-antigens in genetically susceptible individuals. 

**Aetiopathogenesis**
*   **Genetic Factors**: Genetic susceptibility is linked to mutations in the NOD2 and ATG16L1 genes. Defective epithelial anti-microbial function may contribute to the genesis of the disease.
*   **Microbial Factors**: Microbes provide an antigenic trigger to a fundamentally dysregulated immune system.
*   **Inflammation**: Inflammation serves as the final common pathway in the pathogenesis, inducing impaired integrity of the mucosal-epithelial barrier and the loss of surface epithelial cell absorptive function.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of inflammatory bowel disease involving genetic susceptibility, microbial triggers, and chronic inflammation

---

### Crohn's Disease

Crohn's disease is a systemic inflammatory disease that predominantly affects the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], also referred to as terminal ileitis, regional enteritis, or granulomatous colitis. It most commonly involves the terminal ileum, ileocaecal valve, and caecum.

**Clinical & Morphological Features:**
*   **Gross Morphology**: Characterized by multiple, well-demarcated segmental bowel involvements with intervening uninvolved areas known as skip lesions. The affected bowel wall is thick and hard, often resembling a hose pipe. The mucosa exhibits serpiginous ulcers and deep fissures, while the surviving swollen mucosa imparts a classic cobblestone appearance. 
*   **Microscopic Features**: Shows a transmural inflammatory cell infiltrate consisting of [[lymphocytes]], plasma cells, and [[macrophages]]. Non-caseating granulomas (sarcoid-like) are present in all layers of the bowel wall in about 60% of cases. Deep knife-like ulcers are prominent, and the submucosa is widened due to oedema and lymphoid aggregates. 
*   **Immunology**: Mediated by CD4+ TH1 cells producing INF-γ, TNF, and [[Interleukins|IL-12]].

> **Mnemonic for Crohn's disease**: **SISTER MACC**
> *   **S**kip lesions
> *   **I**leum (most commonly affected)
> *   **S**tring sign of Kantor on radiology
> *   **T**ransmural inflammation
> *   **E**xtra-intestinal manifestations (e.g., skin nodules)
> *   **R**ectum is spared

---

### Ulcerative Colitis

Ulcerative colitis is a chronic inflammatory condition that classically begins in the rectum and extends proximally in a continuous manner to involve the sigmoid colon, descending colon, or the entire colon.

**Clinical & Morphological Features:**
*   **Gross Morphology**: Displays continuous lesions without any skip areas. The mucosa is haemorrhagic and extensively ulcerated, often developing pseudopolyps. Unlike Crohn's, the wall is not thickened by fibrosis; however, severe cases can lead to massive bowel distension known as toxic megacolon. 
*   **Microscopic Features**: The inflammatory infiltrate is strictly limited to the mucosa and submucosa. It is characterized by the presence of crypt abscesses and non-specific acute and chronic inflammatory cells (including [[Leukocyte Classification#Neutrophils|neutrophils]], plasma cells, and [[Neutrophil Structure and Function|eosinophils]]). Granulomas are characteristically absent, and ulcers are superficial and broad-based.
*   **Immunology**: Mediated by CD4+ TH2 cells producing [[Cytokines|TGF-β]], IL-4, IL-5, and IL-13. 

> **Mnemonic for Ulcerative Colitis**: **COLITIS**
> *   **C**ontinuous lesions
> *   **O**ften rectum involved (Retrograde spread)
> *   **L**ead pipe appearance on radiology

> [!warning] Diagram Alert
> table or diagram comparing the anatomical distribution and gross features of Crohn's disease (skip lesions, cobblestone) versus Ulcerative colitis (continuous lesions, pseudopolyps)

---

### Differences between Crohn's Disease and Ulcerative Colitis

| Feature | Crohn's disease | Ulcerative colitis |
| :--- | :--- | :--- |
| **Site of Involvement** | Terminal ileum, caecum. | Rectum, colon. |
| **Distribution of Lesions** | Skip lesions. | Continuous lesions. |
| **Gross Appearance** | Cobblestone appearance. | Pseudopolyps. |
| **Wall Features** | Thick, rubbery, hose pipe appearance. | Normal or reduced width; Toxic megacolon. |
| **Ulcers** | Deep knife-like, serpiginous. | Superficial, broad-based. |
| **Depth of Inflammation** | Typically transmural. | Mucosa and submucosa only. |
| **Microscopic Hallmark** | Non-caseating granulomas, lymphoid aggregates. | Crypt abscesses prominent. |
| **Complications** | Strictures, fissures, fistulae, and sinuses are common. | Colitis Associated Neoplasia (malignant changes after 10 years). |
| **Radiological Appearance** | String sign of Kantor. | Lead pipe appearance. |
| **Associated Lymphocyte** | CD4+ TH1 cells. | CD4+ TH2 cells. |
| **Primary Cytokines** | INF-γ, TNF, IL-12. | TGF-β, IL-4, IL-5, IL-13. |
| **Antibody Marker** | Anti-saccharomyces cerevisiae antibody (ASCA) positive. | p-ANCA (ANCA-P) positive. |
| **Smoking** | Acts as a risk factor. | Acts as protective. |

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
