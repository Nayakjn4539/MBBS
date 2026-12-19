---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 611
---

# Indeterminate Colitis

*Please note: While the provided sources extensively detail the classic features of [[Ulcerative Colitis]] and [[Crohn's Disease]], specific diagnostic criteria and details regarding the clinical entity of Indeterminate Colitis are drawn from outside general medical knowledge and should be independently verified.*

Indeterminate Colitis (IC) is a provisional pathological diagnosis used when a patient presents with clinical and histological features of [[Inflammatory Bowel Disease]] (IBD), but a definitive distinction between Ulcerative Colitis (UC) and Crohn's Disease (CD) cannot be made, even after the gross and microscopic examination of a colectomy specimen. It accounts for approximately 10-15% of all IBD cases at initial presentation.

#### The Diagnostic Dilemma: Blurring the Lines
To understand Indeterminate Colitis, one must first understand the classic contrasting features of UC and CD. IC occurs when a patient exhibits overlapping morphology, making it impossible to assign a single category.

**Table 1: Classic Contrasting Features of UC and CD (The Baseline for Identifying IC)**

| Feature | Ulcerative Colitis (UC) | Crohn's Disease (CD) |
| :--- | :--- | :--- |
| **Gross Distribution** | Continuous involvement, starting from the rectum | Segmental with skip lesions, spares the rectum |
| **Bowel Wall** | Normal or reduced width | Thickened, rubbery, "hose-pipe" appearance |
| **Mucosal Surface** | Haemorrhagic mucosa with broad-based ulcers | Patchy ulceration, deep fissures, "cobblestone" appearance |
| **Depth of Inflammation** | Limited to mucosa and submucosa | Transmural (full-thickness) |
| **Microscopic Hallmark** | Crypt abscesses, non-specific acute/chronic infiltrate | Non-caseating granulomas, mononuclear cell infiltrates |
| **Fibrosis** | Usually absent | Prominent |
| **Complications** | Toxic megacolon, rare fistulae | Strictures, frequent internal/external fistulae |

#### Pathological Scenarios Leading to an "Indeterminate" Diagnosis
The diagnosis of Indeterminate Colitis is often rendered under specific circumstances where the classic pathological rules of IBD are broken or distorted:

1. **Fulminant Colitis and Toxic Megacolon**
   * In severe, acute exacerbations of UC, the massive inflammatory response and ulceration can extend deeply into the muscularis propria, mimicking the **transmural inflammation** classically seen in CD.
   * Severe mucosal destruction obscures classic mucosal architectural changes (like crypt distortion).
2. **Treatment-Altered Morphology**
   * Patients receiving topical therapies (e.g., steroid enemas) may show mucosal healing in the rectum. This mimics the **rectal sparing** normally characteristic of CD.
   * Systemic immunosuppressive therapy can suppress the formation of granulomas in CD, making it resemble UC.
3. **Early or Evolving Disease**
   * In the very early stages of IBD, the pathognomonic features (like deep fissuring ulcers or well-formed granulomas) may not yet have developed.
4. **Overlapping Microscopic Features**
   * The presence of severe crypt abscesses (classic for UC) alongside deep fissure-like ulcers (classic for CD) without the presence of granulomas.

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for classifying inflammatory bowel disease into ulcerative colitis crohns disease or indeterminate colitis based on gross and microscopic features

#### Immunological and Serological Markers
When histology is indeterminate, clinicians often rely on specific serological markers to help lean the diagnosis toward UC or CD. However, in true IC, these may also yield conflicting or negative results.

* **Perinuclear Anti-neutrophil Cytoplasmic Antibodies (p-ANCA):** Typically positive in most cases of UC, but only in a minority of CD cases.
* **Anti-Saccharomyces cerevisiae Antibodies (ASCA):** Typically positive in CD.
* *In IC:* Patients may be negative for both, or occasionally positive for both, failing to resolve the diagnostic dilemma.

#### Clinical Significance and Prognosis
The designation of Indeterminate Colitis has major implications for surgical management. 

* **Surgical Intervention:** The standard surgical cure for severe UC is a Restorative Proctocolectomy with Ileal Pouch-Anal Anastomosis (IPAA). 
* **The Risk:** If a patient diagnosed with IC undergoes an IPAA and later turns out to actually have CD, they are at a very high risk for severe complications, including pouchitis, fistula formation, and pouch failure requiring permanent ileostomy.

#### Mnemonic for Remembering IBD Overlap in IC
To remember why cases become indeterminate, use the mnemonic **BLUR**:
* **B** - **B**owel wall thickness altered (severe UC can cause transmural edema)
* **L** - **L**ack of Granulomas (CD without granulomas looks like UC)
* **U** - **U**ncharacteristic rectal sparing (treated UC mimics CD)
* **R** - **R**apid fulminant disease (Toxic megacolon destroys identifying architecture)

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
