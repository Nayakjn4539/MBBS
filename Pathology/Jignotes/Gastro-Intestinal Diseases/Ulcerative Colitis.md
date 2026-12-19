---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 610
---

# Ulcerative Colitis

Ulcerative Colitis (UC) is a chronic, relapsing [[inflammatory bowel disease]] (IBD) of unknown etiology that primarily affects the colon and rectum. It is characterized by ulcero-inflammatory continuous lesions restricted to the mucosa and submucosa. 

#### Aetiopathogenesis
The exact cause is unknown, but it results from an abnormal immune response to the normal flora of the gut or self-antigens in genetically susceptible individuals.
*   **Genetic Factors:** Strong association with the HLA-DRA antigen.
*   **Immunological Factors:** The inflammatory response is predominantly mediated by CD4+ TH2 cells. Key cytokines involved include TGF-beta, [[Interleukins|IL-4]], IL-5, and IL-13.
*   **Autoantibodies:** p-ANCA (perinuclear anti-neutrophil cytoplasmic antibodies) are positive in the majority of patients (up to 75%).
*   **Environmental Factors:** Interestingly, smoking acts as a protective factor against the development of UC. Oral contraceptives do not show an increased risk for UC.

#### Morphological Features

**Gross (Macroscopic) Features**
*   **Site of Involvement:** Classically begins in the rectum and extends proximally in a continuous, retrograde fashion. It may involve the sigmoid colon, descending colon, transverse colon, or the entire colon (pancolitis). 
*   **Nature of Lesions:** The lesions are continuous without any "skip areas".
*   **Mucosal Appearance:** The mucosa is red, granular, and haemorrhagic with superficial, broad-based ulcers.
*   **Pseudopolyps:** These are very common. They represent islands of regenerating, swollen, surviving mucosa bulging upwards between the areas of ulceration.
*   **Wall Changes:** The bowel wall is of normal thickness, but shortening occurs due to the contraction of the muscularis propria. 
*   **Radiological Sign:** Loss of haustral folds leads to a rigid tube-like appearance, classically termed the lead pipe appearance.

> [!warning] Diagram Alert
> gross appearance of the colon showing continuous superficial ulceration extending from the rectum and multiple pseudopolyps

**Microscopic Features**
*   **Depth of Inflammation:** The inflammatory process is strictly limited to the mucosa and submucosa (unlike the transmural involvement seen in Crohn disease).
*   **Cellular Infiltrate:** The lamina propria shows marked infiltration by acute and chronic inflammatory cells, including [[lymphocytes]], plasma cells, [[Leukocyte Classification#Neutrophils|neutrophils]], [[Neutrophil Structure and Function|eosinophils]], and mast cells.
*   **Crypt Abscesses:** A hallmark microscopic feature. Neutrophils infiltrate the crypt epithelium and accumulate within the crypt lumens.
*   **Granulomas:** Characteristically *absent*.
*   **Fibrosis:** Usually *absent*.

> [!warning] Diagram Alert
> histological section of colonic mucosa showing dense inflammatory infiltrate in the lamina propria and crypt abscesses filled with neutrophils

#### Clinical Features
*   Patients typically present with attacks of abdominal pain and bloody diarrhoea.
*   The clinical course is marked by remitting and relapsing episodes. 

#### Extra-Intestinal Associations
*   [[Primary sclerosing cholangitis]] (PSC) is strongly associated with UC.
*   Autoimmune manifestations such as [[ankylosing spondylitis]], sacroiliitis, migratory polyarthritis, [[erythema nodosum]], and [[Anterior Uveitis|uveitis]] may occur.

#### Complications
*   **Toxic Megacolon:** Severe inflammation leading to marked colonic distension and paralysis of the neuromuscular tone, carrying a high risk of rupture.
*   **Malignancy:** Increased risk of [[colorectal carcinoma]] (Colitis-Associated Neoplasia or CAN). The risk correlates with the extent of colonic involvement (highest in pancolitis) and the duration of the disease (infrequent before 10 years of disease).
*   *Note:* Fistulae and fibrous strictures are extremely rare or never seen.

---

### Mnemonic for Ulcerative Colitis
To remember the key features of Ulcerative Colitis, use the mnemonic **COLITIS**:
*   **C**ontinuous lesions
*   **O**ften rectum involved
*   **L**ead pipe appearance on radiology
*   **I**nflammation is limited to mucosa/submucosa
*   **T**oxic megacolon risk
*   **I**mmune mediators: p-ANCA positive, CD4+ TH2 cells
*   **S**moking is protective

---

### Comparison: Ulcerative Colitis vs. Crohn's Disease

| Feature | Ulcerative Colitis | [[Crohn Disease]] |
| :--- | :--- | :--- |
| **Macroscopic / Gross Features** | | |
| **Distribution** | Begins in rectum, continuous spread | Terminal ileum and caecum common; skip lesions present |
| **Ulcers** | Superficial, broad-based | Deep, knife-like, linear, serpiginous |
| **Mucosal Appearance** | Pseudopolyps | Cobblestone appearance |
| **Wall Thickness** | Normal or thinned (toxic megacolon) | Thick, rubbery, "hose pipe" |
| **Microscopic Features** | | |
| **Depth of Inflammation** | Mucosa and submucosa | Transmural (entire wall thickness) |
| **Granulomas** | Absent | Non-caseating granulomas present |
| **Crypt Abscesses** | Very prominent | Less common |
| **Fibrosis** | Usually absent | Commonly present |
| **Immunology & Serology** | | |
| **T-cell Profile** | CD4+ TH2 cells | CD4+ TH1 cells |
| **Autoantibodies** | p-ANCA positive | ASCA (Anti-Saccharomyces cerevisiae antibodies) positive |
| **Complications** | | |
| **Strictures / Fistulae** | Never / Extremely rare | Common |
| **Malignant Potential** | High (Colitis-Associated Neoplasia) | Less prominent |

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
