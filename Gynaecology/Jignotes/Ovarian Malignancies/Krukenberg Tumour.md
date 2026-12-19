---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Malignancies
up: 300
---

# Krukenberg Tumour

### Krukenberg Tumor

**Definition**
A [[Krukenberg Tumour#Krukenberg Tumor|Krukenberg tumor]] is a metastatic malignancy of the ovary, characterized by the presence of mucin-filled signet-ring cells. It accounts for approximately 5-6% of all ovarian tumors. While the term is often used loosely for any metastatic ovarian tumor, strictly speaking, it refers to those with the specific signet-ring pathology.

**Etiology and Primary Sites**
These tumors are secondary neoplasms. The primary site of malignancy is usually in the gastrointestinal tract.
*   **Stomach:** The most common primary site (specifically carcinoma of the pylorus).
*   **Colon:** Colorectal adenocarcinoma.
*   **Breast:** Second most common site after GIT.
*   **Others:** Biliary tract, appendix, [[pancreas]], or [[bladder]].

**Pathogenesis and Route of Spread**
*   **Retrograde Lymphatic Spread:** This is the most widely accepted theory. Cancer cells spread from the stomach to the superior gastric lymph nodes, then retrograde into the ovarian lymphatics.
*   **Hematogenous spread:** Possible but less common for this specific type.
*   **Transcoelomic spread:** Direct implantation (less likely to produce the classic enclosed stroma of a Krukenberg tumor).

**Clinical Features**
*   **Symptoms:**
    *   Often asymptomatic regarding the ovaries; symptoms may relate to the primary tumor (e.g., dyspepsia, weight loss).
    *   Abdominal pain or distension.
    *   Menstrual irregularities (rarely virilization due to stromal reaction).
    *   The ovarian metastatic mass is often discovered *before* the primary lesion.
*   **Signs:**
    *   **Bilateral masses:** In approximately 80% of cases.
    *   **Solidity:** Firm or hard consistency.
    *   **Mobility:** Usually mobile (unlike primary ovarian malignancies which are often fixed due to adhesions).

**Pathology**

**1. Gross Appearance**
*   **Bilaterality:** Usually bilateral (80%).
*   **Consistency:** Solid, firm, or "waxy".
*   **Shape:** The shape of the ovary is generally retained (reniform or kidney-shaped).
*   **Surface:** Smooth or **bosselated** (knobby) surface.
*   **Capsule:** Usually intact with no adhesions to surrounding structures.
*   **Cut Section:** Solid, variegated, often with gelatinous or mucinous areas.

> [!warning] Diagram Alert
> Gross appearance of Krukenberg tumor showing bilateral, solid, bosselated ovarian masses retaining the shape of the ovary

**2. Microscopic Appearance**
*   **Signet-Ring Cells:** The hallmark feature. These are malignant cells containing abundant intracytoplasmic mucin that pushes the nucleus to the periphery (eccentric nucleus), giving the appearance of a signet ring.
*   **Stromal Reaction:** The ovarian stroma typically shows marked cellularity (sarcomatoid proliferation).
*   **Staining:** The cytoplasmic vacuoles stain positive for **mucin** (e.g., with Mucicarmine stain).

> [!warning] Diagram Alert
> Histology slide showing Signet Ring Cells with mucin vacuoles pushing nuclei to the side in a cellular stroma

**Differential Diagnosis**
It is crucial to differentiate a Krukenberg tumor (metastatic) from a primary ovarian carcinoma.

| Feature | Primary Ovarian Carcinoma | Krukenberg Tumor (Metastatic) |
| :--- | :--- | :--- |
| **Consistency** | Usually Cystic or Solid/Cystic | Solid |
| **Capsule** | Often breached | Intact |
| **Mobility** | Restricted/Fixed (Adhesions) | Mobile (No adhesions) |
| **Surface** | Irregular | Bosselated but smooth |
| **Laterality** | Often Unilateral (except Serous) | Usually Bilateral |
| **Histology** | Complex papillary structures | Signet-ring cells, stromal reaction |

**Diagnosis**
*   **Imaging:** [[Ultrasonography]] or [[Computed Tomographyscan|CT scan]] reveals solid, bilateral adnexal masses.
*   **Endoscopy:** Upper GI endoscopy (gastroscopy) and colonoscopy are mandatory to locate the primary tumor.
*   **Tumor Markers:**
    *   **CEA** (Carcinoembryonic Antigen): Often elevated.
    *   **CA-125:** May be elevated but less specific than in primary ovarian cancer.
*   **Immunohistochemistry:** Helps identify the primary source (e.g., CK7, CK20, CDX2).

**Management**
*   **Search for Primary:** Thorough investigation to find the primary lesion (Stomach/Colon/Breast).
*   **Palliative Surgery:** Surgical removal of the ovarian masses (metastatectomy) may be performed for symptom relief (pain/pressure) or if the primary tumor is resectable and the ovarian mets are isolated.
*   **Chemotherapy:** Systemic chemotherapy directed at the primary tumor type (e.g., gastric or colorectal protocols).
*   **Prognosis:** The prognosis is generally **poor** (bleak) as this represents Stage IV disease of the primary cancer.

**Mnemonic**
To remember the features of Krukenberg Tumor: **"BSW"**
*   **B** - **B**ilateral / **B**osselated surface
*   **S** - **S**olid / **S**tomach (primary) / **S**ignet ring cells
*   **W** - **W**axy consistency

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
