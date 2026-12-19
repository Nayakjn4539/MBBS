---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 742
---

# Cystitis Glandularis

*Please note: Detailed information regarding the pathogenesis, morphology, and clinical features of Cystitis Glandularis is not explicitly detailed in the provided sources and is drawn from my external medical knowledge. You may want to independently verify this information. The sources do importantly note its related condition, cystitis cystica, as a precursor for bladder adenocarcinoma.*

### Cystitis Glandularis

**Definition**
Cystitis glandularis is a benign, chronic reactive inflammatory condition of the [[urinary bladder]] characterized by the proliferation and glandular metaplasia of the urothelium (transitional epithelium). It is a common hyperplastic response to chronic mucosal irritation. 

#### Aetiology & Pathogenesis
The condition occurs as a defensive metaplastic response to long-standing irritation or chronic inflammation of the bladder mucosa. 

**Common Causes (Irritants):**
*   Recurrent or chronic urinary tract infection
*   Calculi (bladder stones)
*   Long-term indwelling catheters
*   Bladder outlet obstruction (e.g., [[benign prostatic hyperplasia]])
*   Neurogenic bladder

**Sequential Pathogenesis:**
The transformation from normal tissue to a glandular appearance happens in a stepwise, recognizable morphological sequence:
1.  **Hyperplasia:** Chronic irritation stimulates the normal urothelium to undergo hyperplasia.
2.  **Downward Invagination:** The hyperplastic urothelium proliferates downwards into the underlying lamina propria, forming solid spherical nests of cells known as Brunn nests (or nests of von Brunn).
3.  **Cystic Degeneration:** The central cells within these solid Brunn nests undergo degeneration and liquefaction, forming cystic spaces filled with clear fluid. This stage is termed [[cystitis cystica]].
4.  **Glandular Metaplasia:** The cells lining these cystic spaces undergo metaplastic transformation into cuboidal or columnar mucous-secreting cells. This final stage is termed cystitis glandularis.

> [!warning] Diagram Alert
> Flowchart showing the sequential pathogenesis from normal urothelium -> Hyperplasia -> Brunn nests -> Cystitis cystica -> Cystitis glandularis

#### Morphological Variants
Based on the histological appearance of the metaplastic epithelial cells, cystitis glandularis is divided into two main types:

| Variant Type | Microscopic Features | Clinical Significance |
| :--- | :--- | :--- |
| **Typical (Non-intestinal) Type** | Lined by simple cuboidal to low columnar epithelium. No prominent mucin production. | Purely reactive; negligible malignant potential. |
| **Intestinal Type** | Lined by tall columnar epithelium with abundant apical mucin and prominent goblet cells (resembling intestinal mucosa). | When extensive, it is considered a precursor lesion that may predispose to [[adenocarcinoma]] of the urinary bladder. |

#### Gross and Microscopic Pathology

**Gross Appearance:**
*   Most commonly located at the **bladder neck** or **trigone**.
*   Lesions can appear as irregular, raised, cobblestone-like, or velvety areas.
*   In severe cases, it can form nodular or polypoid masses that mimic a true urothelial neoplasm on cystoscopy.

**Microscopic Features:**
*   The lamina propria contains well-defined nests and cystic spaces.
*   Spaces are lined by cuboidal to tall columnar epithelium.
*   Presence of mucin-secreting goblet cells (in the intestinal variant).
*   The surrounding lamina propria usually displays prominent chronic inflammatory infiltrates ([[lymphocytes]], plasma cells, and [[macrophages]]).
*   No cytological atypia or malignant features (unless superimposed dysplasia is present).

#### Clinical Features
Many patients are completely asymptomatic, and the condition is discovered incidentally during a cystoscopy performed for other reasons. Symptomatic patients typically present with:
*   Irritative voiding symptoms: **Frequency**, **urgency**, and **dysuria**.
*   Microscopic or macroscopic [[haematuria]].
*   Pelvic pain or suprapubic discomfort.
*   Rarely, mucoid urethral discharge (if extensive intestinal metaplasia is present).

#### Complications and Prognosis
*   **Mass Effect:** Can form florid polypoid masses mimicking bladder cancer or causing obstruction at the bladder neck or ureteral orifices (leading to hydronephrosis).
*   **Malignant Transformation:** While cystitis glandularis itself is benign, the **intestinal variant**, especially when accompanied by extensive dysplasia or exstrophy of the bladder, is a known risk factor for developing primary adenocarcinoma of the urinary bladder. 

#### Mnemonic
To remember the pathogenesis sequence and key features, use the mnemonic **"BIG C"**:
*   **B** - Brunn nests (first step of downgrowth)
*   **I** - **I**rritation (the primary trigger)
*   **G** - **G**oblet cells (seen in the intestinal variant)
*   **C** - Cystitis cystica transforms into cystitis glandularis
*   **C** - **C**arcinoma risk (adenocarcinoma with the intestinal type)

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
